# Batch_022 - Doors and windows, compact and wide

40 catalog rows, each with its own construction:

* **ORRA-0541 to 0560**, V2 "compact": doors, hatches, windows, shutters and fittings for the narrow houses and lanes.
* **ORRA-1041 to 1060**, V3 "wide altered frame": the same twenty subjects for the wide openings, with another frame, another number of leaves or another way of opening.

The V1 pieces are in Batch_008 (0041 to 0060). No piece here is a V1 piece at another size; the table "What is different" below says what was changed for every row.

Leaves, sashes, shutters, flaps, props and blinds are separate companion meshes with the pivot on their hinge or slide line. Staging only. Nothing here touches the live Orra project.

## Look

Deep green louvred shutters and joinery, riveted green iron, copper hoods, brass handles, varnished or bare timber, pale limestone surrounds. The green iron and brass are the materials of Batch_021, the
timber, stone, lead and glass those of Batch_008. The same material name always means the same texture.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). x runs along the wall, y = 0 is the outer wall face, the wall body lies behind it (y > 0).
* **Doors:** z = 0 is the finished floor, x = 0 the middle of the opening. Most streets lie at z = -0.15 m. What stands on the street reaches down to z = -0.30 m: the seats of 1046, the post feet of 1047, the
  wheel guards of 1042 and the guide stones of 0545 and 1045. **Windows:** z = 0 is the sill of the opening, x = 0 its middle. **Hatches:** z = 0 is the paving. **Fittings:** see the pivot column.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* The point where a moving part belongs is in `manifest.json` under `snap.connections` of the fixed part, with the axis.
* All moving parts are modelled closed. Exceptions: the hanging shutters 0554 are modelled folded open, 0544_Prop lies flat.

## Openings

The sizes come from the houses of Batch_019, from Batch_005 and from the wall code of the building generator (outer walls 0.30 m thick). Frames keep 20 mm of play to doors, 15 to 20 mm to windows; the gap
is closed by a plastered packing strip behind the frame.

| Row | Opening, width x height | Remarks |
|---|---|---|
| 0541 PivotDoor | 1.12 x 2.20 m | inner half of the wall; takes the same opening as ORRA-0041 |
| 0542 IronWarehouseDoor | 1.70 x 2.18 m | |
| 0543 FrenchDoor | 1.15 x 2.45 m, segment arch, rise 0.20 m | |
| 0544 FlushHatch | hole of 1.22 x 1.22 m in the paving | 0.90 x 0.90 m clear |
| 0545 TelescopeDoor | 1.80 x 2.20 m | 1.05 m of free wall on the right |
| 0546 ShoulderedStoneFrame | 1.50 x 2.75 m, segment arch, rise 0.45 m | leaves 1.12 x 2.20 m for ORRA-0041 or 0541 |
| 0547 FlatCarvedFrame | around 1.12 x 2.20 m | on the wall face, no stone surround under it |
| 0548 SlideKitchenWindow | 0.80 x 0.70 m | |
| 0549 ArchedDisplayWindow | 2.30 x 1.95 m, sill 0.50 m | |
| 0550 SlimClerestory | 0.55 x 1.90 m, round head | |
| 0551 PortLight | round, 0.70 m | |
| 0552 TallLeadedWindow | 0.75 x 2.10 m, round head | |
| 0553 to 0556, 0559 | 0.90 x 1.10 m | the most common narrow window |
| 0557 PlanterBasket | under windows from 0.70 m width | hang it 0.12 m below the sill |
| 0558 RoofLight | 0.50 x 1.00 m between rafters | turn it to the roof pitch |
| 0560 RowTransom | 1.12 x 0.30 m | over doors of 1.12 m |
| 1041 SideLightDoor | 1.50 x 2.20 m | leaf 0.87 m, fixed light 0.41 m |
| 1042 CartDoor, 1045 PartingDoor | 2.50 x 2.75 m | 1045 needs 1.35 m of free wall on both sides and 0.45 m above |
| 1043 FanLightDoor | 1.90 x 2.70 m, segment arch, rise 0.40 m | |
| 1044 BarrelHatch | hole of 2.00 x 1.60 m | 1.64 x 1.24 m clear, kerb 0.34 m high |
| 1046 SeatPortal | 2.50 x 2.95 m, segment arch, rise 0.35 m | leaves 1.12 x 2.20 m; the door frame sits 9 cm further back than usual; the room side is plastered |
| 1047 PostHoodFrame | in front of 1.90 x 2.35 m | 2.60 m wide, 1.0 m of plain wall above; no stone surround under the posts |
| 1048 OffsetKitchenWindow | 1.10 x 1.20 m | |
| 1049 GlassCaseWindow | in front of 2.60 x 1.95 m, sill 0.55 m | 0.49 m deep, 0.30 m of plain wall above |
| 1050 BroadClerestory | 1.30 x 2.30 m, segment arch, rise 0.45 m | |
| 1051 HalfRoundWindow | round, 0.90 m | |
| 1052 SunriseLeadedWindow | 1.40 x 2.50 m, segment arch, rise 0.50 m | |
| 1053 to 1056, 1059 | 1.40 x 1.30 m | |
| 1057 StepLedge | under windows from 1.30 m | upper board 0.15 m below the sill |
| 1058 GlassRoofField | grid of 2.00 x 2.00 m | from 15 degrees of pitch |
| 1060 RayTransom | 1.90 x 0.60 m, segment arch, rise 0.40 m | over double doors of 1.90 m |

## What is different

| Subject | V1, Batch_008 | V2, compact | V3, wide |
|---|---|---|---|
| Plank door | 0041: one leaf on strap hinges, opens outwards | 0541: no side posts; the leaf turns on its own round post in two sockets, opens inwards, speak hole with a slide | 1041: opening for two leaves divided by a post into one leaf and a fixed side light; planks lying outside, upright inside |
| Warehouse doors | 0042: two equal timber leaves | 0542: rolled-iron frame, one wide and one narrow leaf in angle-iron rims | 1042: cart doors with panes above and a wicket for people in the right leaf |
| Town door | 0043: one leaf under a round arch | 0543: two glazed French leaves that follow the arch, no transom | 1043: one leaf in the middle, two side lights, fan of six fields |
| Cellar hatch | 0044: sloping kerb, two leaves | 0544: flush with the paving, one flap on a prop | 1044: kerb of 2.00 x 1.60 m with two counterweighted lids and skids for casks |
| Sliding door | 0045: one leaf on one rail | 0545: two leaves behind each other on a double box rail | 1045: two leaves that part in the middle, wheels on a flat iron rail |
| Stone door frame | 0046: splayed, 2.00 m wide | 0546: shouldered lintel, square reveals | 1046: arched porch with two stone seats |
| Carved frame | 0047: deep moulded surround | 0547: flat boards with low relief | 1047: posts and brackets with a gabled copper hood |
| Kitchen window | 0048: fixed, two equal shutters | 0548: sideways sliding sash, one top-hung louvred shutter on two stays | 1048: post off the middle, fixed light and casement, unequal shutters |
| Display window | 0049: canted, sticks out | 0549: flat in the wall, arched timber glazing | 1049: case of iron and glass with its own glass roof |
| Clerestory | 0050: timber, two columns, hopper | 0550: iron, one column, the middle light turns on upright pins | 1050: iron, three columns, two vents |
| Round window | 0051: timber ring, turns on a level axle | 0551: cast iron ring, brass light hinged at the side | 1051: post in the middle, two half-round casements |
| Leaded window | 0052: two lights, diamond panes | 0552: one field of oblong panes with a coloured border | 1052: three lights with long hexagons under a fan of rays |
| Weathered window | 0053: two casements | 0553: box frame, two sashes that slide up and down | 1053: fixed light, two casements, seven top lights |
| Open shutters | 0054: undivided louvred leaves | 0554: folding leaves, two per side | 1054: three-strap leaves with a push-out flap |
| Closed shutters | 0055: planks and a loose bar | 0555: sheet iron with a rod lock | 1055: four quarter leaves, louvred above, panelled below |
| Louver blind | 0056: 17 level blades | 0556: nine upright fins with a link bar | 1056: roller blind of slats in a head box, let down or rolled up |
| Planter ledge | 0057: wooden box on a ledge | 0557: iron basket with coir lining | 1057: ledge with two steps and ten pots |
| Glass roof | 0058: light panel | 0558: hinged roof light on a lead-covered kerb | 1058: ribbed field with a vent flap |
| Window grille | 0059: bellied basket | 0559: flat grille of twisted bars inside the reveal | 1059: balconet railing |
| Transom window | 0060: three parts, turns in the middle | 0560: one row of five lights, hangs on the head | 1060: seven rays around a half disc |

## Moving parts

| Part | Movement | Range (tested) |
|---|---|---|
| PivotDoor_Leaf (0541) | about Z, inwards | 0 to +105 degrees |
| PivotDoor_SpeakSlide (0541) | along +X of the leaf | 0 to 0.27 m |
| IronWarehouseDoor_LeafWide, _LeafNarrow (0542) | about Z, outwards; wide leaf first | 0 to -110, 0 to +110 |
| FrenchDoor_LeafLeft, _LeafRight (0543) | about Z, inwards; left leaf first | 0 to +100, 0 to -100 |
| FlushHatch_Flap (0544) | about X | 0 to -78, then the prop at 75.5 degrees |
| TelescopeDoor_Leaf (0545), two pieces | along +X | inner 0 to 0.965 m, outer 0 to 1.88 m |
| SlideKitchenWindow_Sash (0548) | along -X | 0 to 0.31 m |
| SlideKitchenWindow_AwningShutter (0548) | about X, outwards | 0 to -50, with two stays |
| SlimClerestory_TurnSash (0550) | about Z | 0 to +80 |
| PortLight_Leaf (0551) | about Z, outwards | 0 to -140 |
| BoxSashWindow_Upper, _Lower (0553) | up and down | upper 0 to -0.40 m, lower 0 to +0.36 m |
| FoldShutter leaves (0554) | about Z | first leaf 0 (open) to 180 (closed), second leaf the other way round on the `fold` point |
| IronShutter_Left, _Right (0555) | about Z; right leaf closes first | 0 to -176, 0 to +176 |
| FinBlind_Fin (0556), nine pieces | about Z, all together | 8 (closed) to 80 (open), either way; not under 5 degrees |
| RoofLight_Sash (0558) | about X | 0 to -35 |
| RowTransom_Sash (0560) | about X, outwards | 0 to -40 |
| SideLightDoor_Leaf (1041), FanLightDoor_Leaf (1043) | about Z, outwards | 0 to -110 |
| CartDoor_LeafLeft, _LeafRight, _Wicket (1042) | about Z, outwards | 0 to -105, 0 to +105, wicket 0 to +100 |
| BarrelHatch_Lid (1044), two pieces | about its own Y | 0 to +78 |
| PartingDoor_LeafLeft, _LeafRight (1045) | sideways | 0 to 1.30 m each |
| OffsetKitchenWindow_Casement (1048) | about Z, outwards; right shutter must be open | 0 to +95 |
| OffsetKitchenWindow shutters (1048) | about Z | 0 to -176 (left), 0 to +176 (right) |
| BroadClerestory_Vent (1050), two pieces | about X, inwards | 0 to -30 |
| HalfRoundWindow_LeafLeft, _LeafRight (1051) | about Z, outwards | 0 to +82, 0 to -82 |
| TripleCasement_LeafLeft, _LeafRight (1053) | about Z, outwards | 0 to -95, 0 to +95 |
| FlapShutter_Left, _Right (1054) | about Z | 0 to -176, 0 to +176 |
| FlapShutter_PushFlap (1054), two pieces | about X, relative to the leaf | 0 to -45 |
| QuarterShutter leaves (1055) | about Z | left 0 to -176, right 0 to +176 |
| GlassRoofField_VentFlap (1058) | about X | 0 to -35 |
| RayTransom_Sash (1060) | about X, inwards | 0 to -25 |

`SlatRoller_Down` and `SlatRoller_Up` (1056) are two states of one blind: show one of them.

## Hanging the shutters

Hinge line: 5 mm outside the edge of the opening, 52 mm in front of the wall, leaf origin 16 mm above the sill. Use two `ORRA-0554_FoldShutter_WallPin` per leaf (three for 1054), origin on the hinge line.
Heights of the pins above the leaf origin, with H = height of the leaf (opening height less 30 mm):

| Row | `pin` heights |
|---|---|
| 0554, H = 1.07 m | 0.15 and H - 0.15 |
| 0555, H = 1.07 m | 0.16 and H - 0.16 |
| 1054, H = 1.27 m | 0.060, 0.600 and H - 0.040 |
| 1055, lower leaf 0.565 m, upper leaf 0.705 m high | 0.085 and leaf height - 0.085 for each leaf; the upper leaves start 0.565 m above the lower ones |

Closed shutters lie in front of the window. They fit in front of 0553, 1053, 0559 and any window that keeps behind the wall face. Shutters and the balconet 1059 do not go together on one window.

## Glass

* Follow `UNREAL_IMPORT.md`, section 4c. Panes use `M_BM_WindowGlass`, the large clear ones `M_BM_PaneGlass`, coloured ones
  `M_BM_GlassSeaGreen` and `M_BM_GlassAmber`. With Nanite on, use the opaque dark version. Where the room behind is open to the
  player, use the see-through version and turn Nanite off for that mesh (two automatic LODs).
* **Always clear, Nanite off:** 0549, 0558_RoofLight_Sash, 1049, 1058 and its flap. The notes in the manifest say so.
* There is no room, curtain or display behind any window except the empty display boards of 0549 and 1049.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0541_PivotDoor_Stops | primary | 1.12 x 0.3 x 2.31 | one-off | 1,934 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0541_PivotDoor_Leaf | companion | 1.06 x 0.13 x 2.1 | one-off | 3,576 | 2 | axis of the turning post at floor level; the leaf runs along +X when closed |
| ORRA-0541_PivotDoor_SpeakSlide | companion | 0.25 x 0.04 x 0.21 | one-off | 144 | 1 | lower left corner, front of the board |
| ORRA-0542_IronWarehouseDoor_Frame | primary | 1.7 x 0.3 x 2.29 | one-off | 2,086 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0542_IronWarehouseDoor_LeafWide | companion | 1.03 x 0.16 x 2.09 | one-off | 3,545 | 1 | hinge axis, 10 mm above the floor |
| ORRA-0542_IronWarehouseDoor_LeafNarrow | companion | 0.57 x 0.1 x 2.09 | one-off | 2,865 | 1 | hinge axis, 10 mm above the floor |
| ORRA-0543_FrenchDoor_ArchedFrame | primary | 1.15 x 0.3 x 2.56 | one-off | 1,170 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-0543_FrenchDoor_LeafLeft | companion | 0.5 x 0.15 x 2.35 | one-off | 3,152 | 1 | hinge axis at floor level, on the room side; modelled closed |
| ORRA-0543_FrenchDoor_LeafRight | companion | 0.52 x 0.08 x 2.35 | one-off | 2,740 | 1 | hinge axis at floor level, on the room side; modelled closed |
| ORRA-0544_FlushHatch_Rim | primary | 1.2 x 1.2 x 0.65 | one-off | 3,914 | 4 | middle of the hatch on the paving surface |
| ORRA-0544_FlushHatch_Flap | companion | 0.89 x 0.9 x 0.09 | one-off | 2,866 | 1 | hinge axis at the back edge; modelled closed, 4 mm above the paving |
| ORRA-0544_FlushHatch_Prop | companion | 0.01 x 0.51 x 0.03 | one-off | 136 | 1 | axis on the iron rim; modelled level, pointing to +Y |
| ORRA-0545_TelescopeDoor_Track | primary | 3 x 0.37 x 2.83 | one-off | 3,718 | 1 | middle of the opening on the outer wall face, floor level |
| ORRA-0545_TelescopeDoor_Leaf | companion | 0.96 x 0.05 x 2.34 | one-off | 3,034 | 1 | lower left corner on the middle plane of the leaf, floor level |
| ORRA-0546_ShoulderedStoneFrame | primary | 1.51 x 0.33 x 2.76 | one-off | 4,840 | 6 | middle of the opening on the outer wall face, floor level |
| ORRA-0547_FlatCarvedFrame | primary | 1.39 x 0.06 x 2.6 | one-off | 6,756 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0548_SlideKitchenWindow_Frame | primary | 0.88 x 0.29 x 0.8 | one-off | 1,716 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0548_SlideKitchenWindow_Sash | companion | 0.35 x 0.04 x 0.55 | one-off | 492 | 1 | middle of the lower edge, front face |
| ORRA-0548_SlideKitchenWindow_AwningShutter | companion | 0.9 x 0.05 x 0.73 | one-off | 1,444 | 1 | hinge line above the opening, modelled closed (hanging straight down) |
| ORRA-0548_SlideKitchenWindow_Stay | companion | 0.01 x 0.58 x 0.03 | one-off | 164 | 1 | axis on the wall; modelled level, pointing to the street |
| ORRA-0549_ArchedDisplayWindow | primary | 2.3 x 0.54 x 2.07 | one-off | 8,440 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0550_SlimClerestory_Frame | primary | 0.55 x 0.15 x 1.9 | one-off | 1,102 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0550_SlimClerestory_TurnSash | companion | 0.42 x 0.06 x 0.69 | one-off | 524 | 1 | upright axis through the middle, lower edge |
| ORRA-0551_PortLight_Ring | primary | 0.71 x 0.09 x 0.71 | one-off | 1,274 | 14 | centre of the round opening on the outer wall face |
| ORRA-0551_PortLight_Leaf | companion | 0.6 x 0.04 x 0.58 | one-off | 2,252 | 1 | hinge axis on the left side |
| ORRA-0552_TallLeadedWindow | primary | 0.75 x 0.18 x 2.1 | one-off | 4,504 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0553_BoxSashWindow_Frame | primary | 0.9 x 0.2 x 1.1 | one-off | 1,052 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0553_BoxSashWindow_Upper | companion | 0.74 x 0.03 x 0.54 | one-off | 808 | 1 | middle of the lower edge, street face |
| ORRA-0553_BoxSashWindow_Lower | companion | 0.74 x 0.07 x 0.51 | one-off | 590 | 1 | middle of the lower edge, street face |
| ORRA-0554_FoldShutter_LeftFirst | primary | 0.24 x 0.05 x 1.07 | one-off | 2,052 | 1 | hinge line, lower edge; modelled open, flat on the wall |
| ORRA-0554_FoldShutter_LeftSecond | companion | 0.23 x 0.05 x 1.07 | one-off | 1,661 | 1 | fold line on the back of the first leaf |
| ORRA-0554_FoldShutter_RightFirst | companion | 0.24 x 0.05 x 1.07 | one-off | 2,052 | 1 | hinge line, lower edge; modelled open, flat on the wall |
| ORRA-0554_FoldShutter_RightSecond | companion | 0.23 x 0.05 x 1.07 | one-off | 1,661 | 1 | fold line on the back of the first leaf |
| ORRA-0554_FoldShutter_WallPin | companion | 0.04 x 0.06 x 0.12 | one-off | 246 | 1 | hinge line, at the height of the strap hinge |
| ORRA-0555_IronShutter_Left | primary | 0.49 x 0.02 x 1.07 | one-off | 1,456 | 1 | hinge line, lower edge; modelled closed |
| ORRA-0555_IronShutter_Right | companion | 0.46 x 0.04 x 1.1 | one-off | 1,614 | 1 | hinge line, lower edge; modelled closed |
| ORRA-0556_FinBlind_Frame | primary | 0.87 x 0.09 x 1.07 | one-off | 1,180 | 4 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0556_FinBlind_Fin | companion | 0.1 x 0.04 x 0.95 | one-off | 316 | 1 | upright axis, lower edge of the fin |
| ORRA-0556_FinBlind_LinkBar | companion | 0.69 x 0.02 x 0.03 | one-off | 416 | 1 | middle of the bar, on the line of the cranks |
| ORRA-0557_PlanterBasket | primary | 0.7 x 0.35 x 0.44 | one-off | 6,144 | 1 | wall face in the middle, z = 0 at the upper band |
| ORRA-0558_RoofLight_Kerb | primary | 0.91 x 1.43 x 0.27 | one-off | 1,892 | 4 | lower left corner of the clear opening on top of the roof covering; +Y runs up the slope |
| ORRA-0558_RoofLight_Sash | companion | 0.61 x 1.1 x 0.46 | one-off | 1,215 | 1 | hinge axis at the upper edge |
| ORRA-0559_TwistGrille | primary | 0.93 x 0.04 x 1.08 | one-off | 6,336 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0560_RowTransom_Frame | primary | 1.12 x 0.12 x 0.3 | one-off | 560 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0560_RowTransom_Sash | companion | 1 x 0.17 x 0.19 | one-off | 1,042 | 1 | hinge axis under the head |
| ORRA-1041_SideLightDoor_Frame | primary | 1.5 x 0.3 x 2.31 | one-off | 2,624 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-1041_SideLightDoor_Leaf | companion | 0.87 x 0.17 x 2.09 | one-off | 6,320 | 1 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-1042_CartDoor_Frame | primary | 3.03 x 0.49 x 3.05 | one-off | 2,878 | 5 | middle of the opening on the outer wall face, floor level |
| ORRA-1042_CartDoor_LeafLeft | companion | 1.18 x 0.1 x 2.61 | one-off | 3,958 | 1 | hinge axis, 10 mm above the floor |
| ORRA-1042_CartDoor_LeafRight | companion | 1.15 x 0.11 x 2.61 | one-off | 2,054 | 4 | hinge axis, 10 mm above the floor |
| ORRA-1042_CartDoor_Wicket | companion | 0.75 x 0.1 x 1.79 | one-off | 1,832 | 1 | hinge axis at the lower edge; hangs in the right leaf |
| ORRA-1043_FanLightDoor_Frame | primary | 1.9 x 0.31 x 2.81 | one-off | 4,556 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-1043_FanLightDoor_Leaf | companion | 0.96 x 0.16 x 2.05 | one-off | 3,660 | 1 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-1044_BarrelHatch_Kerb | primary | 2.17 x 1.61 x 1.07 | one-off | 6,676 | 5 | middle of the kerb on the paving surface |
| ORRA-1044_BarrelHatch_Lid | companion | 1.4 x 1.59 x 0.11 | one-off | 2,696 | 2 | hinge axis in the middle; right lid, it reaches towards -X |
| ORRA-1045_PartingDoor_Rail | primary | 5.34 x 0.22 x 3.36 | one-off | 2,952 | 1 | middle of the opening on the outer wall face, floor level |
| ORRA-1045_PartingDoor_LeafLeft | companion | 1.34 x 0.1 x 3.13 | one-off | 5,882 | 1 | meeting edge at floor level, middle plane of the leaf |
| ORRA-1045_PartingDoor_LeafRight | companion | 1.31 x 0.1 x 3.13 | one-off | 5,690 | 1 | meeting edge at floor level, middle plane of the leaf |
| ORRA-1046_SeatPortal | primary | 2.5 x 0.52 x 3.25 | one-off | 10,544 | 14 | middle of the opening on the outer wall face, floor level |
| ORRA-1047_PostHoodFrame | primary | 2.6 x 0.65 x 3.74 | one-off | 5,488 | 9 | middle of the opening on the outer wall face, floor level |
| ORRA-1048_OffsetKitchenWindow_Frame | primary | 1.18 x 0.27 x 1.2 | one-off | 1,912 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1048_OffsetKitchenWindow_Casement | companion | 0.3 x 0.08 x 1.06 | one-off | 932 | 1 | hinge line, z = 0 at sill level |
| ORRA-1048_OffsetKitchenWindow_ShutterLeft | companion | 0.7 x 0.05 x 1.17 | one-off | 3,024 | 1 | hinge line, lower edge of the shutter; modelled closed |
| ORRA-1048_OffsetKitchenWindow_ShutterRight | companion | 0.44 x 0.06 x 1.17 | one-off | 1,752 | 1 | hinge line, lower edge of the shutter; modelled closed |
| ORRA-1049_GlassCaseWindow | primary | 2.82 x 0.78 x 2.69 | one-off | 10,124 | 6 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1050_BroadClerestory_Frame | primary | 1.3 x 0.15 x 2.3 | one-off | 2,854 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1050_BroadClerestory_Vent | companion | 0.38 x 0.09 x 0.44 | one-off | 614 | 1 | level axis through the lower edge |
| ORRA-1051_HalfRoundWindow_Frame | primary | 0.91 x 0.08 x 0.91 | one-off | 1,376 | 15 | centre of the round opening on the outer wall face |
| ORRA-1051_HalfRoundWindow_LeafLeft | companion | 0.35 x 0.08 x 0.74 | one-off | 934 | 1 | hinge line on the post, middle of the window |
| ORRA-1051_HalfRoundWindow_LeafRight | companion | 0.35 x 0.08 x 0.74 | one-off | 934 | 1 | hinge line on the post, middle of the window |
| ORRA-1052_SunriseLeadedWindow | primary | 1.4 x 0.19 x 2.5 | one-off | 14,438 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1053_TripleCasement_Frame | primary | 1.4 x 0.16 x 1.3 | one-off | 2,668 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1053_TripleCasement_LeafLeft | companion | 0.35 x 0.08 x 0.85 | one-off | 792 | 1 | hinge line, z = 0 at sill level |
| ORRA-1053_TripleCasement_LeafRight | companion | 0.35 x 0.08 x 0.85 | one-off | 792 | 1 | hinge line, z = 0 at sill level |
| ORRA-1054_FlapShutter_Left | primary | 0.71 x 0.05 x 1.27 | one-off | 2,206 | 4 | hinge line, lower edge; modelled closed |
| ORRA-1054_FlapShutter_Right | companion | 0.71 x 0.05 x 1.27 | one-off | 2,206 | 4 | hinge line, lower edge; modelled closed |
| ORRA-1054_FlapShutter_PushFlap | companion | 0.56 x 0.06 x 0.45 | one-off | 877 | 1 | hinge axis at the upper edge |
| ORRA-1055_QuarterShutter_UpperLeft | companion | 0.74 x 0.05 x 0.71 | one-off | 2,044 | 1 | hinge line, lower edge of this leaf; modelled closed |
| ORRA-1055_QuarterShutter_UpperRight | companion | 0.71 x 0.1 x 0.71 | one-off | 2,188 | 1 | hinge line, lower edge of this leaf; modelled closed |
| ORRA-1055_QuarterShutter_LowerLeft | primary | 0.73 x 0.05 x 0.57 | one-off | 1,332 | 1 | hinge line, lower edge of this leaf; modelled closed |
| ORRA-1055_QuarterShutter_LowerRight | companion | 0.71 x 0.1 x 0.57 | one-off | 1,492 | 1 | hinge line, lower edge of this leaf; modelled closed |
| ORRA-1056_SlatRoller_Head | primary | 1.43 x 0.18 x 1.08 | one-off | 1,696 | 1 | middle of the opening on the wall face, z = 0 at the lower edge of the lintel |
| ORRA-1056_SlatRoller_Down | companion | 1.35 x 0.03 x 1.38 | one-off | 1,956 | 1 | upper edge of the hanging blind, middle |
| ORRA-1056_SlatRoller_Up | companion | 1.35 x 0.15 x 0.17 | one-off | 2,052 | 1 | upper edge of the hanging blind, middle |
| ORRA-1057_StepLedge | primary | 1.63 x 0.39 x 0.89 | one-off | 17,059 | 6 | wall face in the middle, z = 0 on top of the lower board |
| ORRA-1058_GlassRoofField_Vented | primary | 2 x 2.01 x 0.21 | one-off | 4,422 | 1 | lower left corner on the underside of the glass; +Y runs up the slope |
| ORRA-1058_GlassRoofField_VentFlap | companion | 1.05 x 0.7 x 0.42 | one-off | 1,844 | 1 | hinge axis at the upper edge |
| ORRA-1059_Balconet | primary | 1.67 x 0.2 x 0.97 | one-off | 8,712 | 3 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1060_RayTransom_Frame | primary | 1.9 x 0.13 x 0.6 | one-off | 2,182 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1060_RayTransom_Sash | companion | 0.2 x 0.05 x 0.33 | one-off | 407 | 1 | level axis at the lower edge, back face |

### Notes per asset

* **ORRA-0541_PivotDoor_Stops**: For an opening of 1.12 x 2.20 m. No side posts: only stops, a head beam with the upper socket and a stone sill with the lower one. The leaf turns on its own post, stands in the inner half of the wall and leaves 0.93 m of clear width; ORRA-0041 leaves 0.89 m.
* **ORRA-0541_PivotDoor_Leaf**: Three broad planks on a round post with iron pins. Opens inwards, into the house, by up to 105 degrees about Z. Speak hole with bars.
* **ORRA-0541_PivotDoor_SpeakSlide**: Slide of the speak hole, on the room side. Moves 0.27 m along +X of the leaf to open.
* **ORRA-0542_IronWarehouseDoor_Frame**: Rolled-iron frame for an opening of 1.70 x 2.18 m, 52 mm wide in front: ORRA-0042 needs 85 mm of timber.
* **ORRA-0542_IronWarehouseDoor_LeafWide**: Wide leaf for every day, left seen from the street, with lever and cover strip; opens first. Opens outwards by up to 110 degrees.
* **ORRA-0542_IronWarehouseDoor_LeafNarrow**: Narrow leaf for goods, bolted at head and foot on the room side. Opens outwards by up to 110 degrees.
* **ORRA-0543_FrenchDoor_ArchedFrame**: Frame for a segment-arched opening of 1.15 x 2.45 m, rise 0.20 m, as in the narrow merchant house and the narrow apartments. No transom: the leaves follow the arch.
* **ORRA-0543_FrenchDoor_LeafLeft**: Left leaf seen from the street, with knob and rod bolt; opens first. Ten small panes. Opens inwards by up to 100 degrees.
* **ORRA-0543_FrenchDoor_LeafRight**: Right leaf with the cover strip; opens second. Ten small panes. Opens inwards by up to 100 degrees.
* **ORRA-0544_FlushHatch_Rim**: Needs a hole of 1.22 x 1.22 m in the paving. Stone rim, angle-iron ledge, stone-lined shaft 0.62 m deep with two climbing irons; the cellar below is not part of it. The ORRA-0044 hatch stands 0.22 to 0.62 m above the street, this one can be walked over.
* **ORRA-0544_FlushHatch_Flap**: Iron-bound flap. Turn it about X by -78 degrees to open it; the prop then stands under it. Ring and rivets rise 10 mm at most.
* **ORRA-0544_FlushHatch_Prop**: Prop: 180 degrees about X = folded away under the closed flap, 75.5 degrees = holds the open flap.
* **ORRA-0545_TelescopeDoor_Track**: Double box rail over an opening of 1.80 x 2.20 m. Both leaves run to the right and stand behind each other, so 1.05 m of free wall is enough; ORRA-0045 needs 2.2 m. The rail hangs 2.32 m above the floor. The guide stone reaches 0.30 m below the floor.
* **ORRA-0545_TelescopeDoor_Leaf**: Use the mesh twice. Inner leaf: slides 0.965 m along +X. Outer leaf: slides 1.88 m along +X and takes the inner one along after half the way. Eight small panes, one diagonal brace.
* **ORRA-0546_ShoulderedStoneFrame**: Fills an arched opening of 1.50 x 2.75 m, rise 0.45 m, and leaves a door place of 1.12 x 2.20 m behind the shoulders, for ORRA-0041 or ORRA-0541. The shoulders narrow the way to 0.79 m only above 2.03 m. Square reveals, no splay: ORRA-0046 is splayed and 2.00 m wide.
* **ORRA-0547_FlatCarvedFrame**: Flat boards nailed round an opening of 1.12 x 2.20 m in place of a stone surround: 11 cm wide and 4 cm deep, so it fits beside a neighbouring pilaster. ORRA-0047 is a deep moulded surround, 24 cm wide. Tendril and leaves in low relief, long eye-shaped piercing in the head.
* **ORRA-0548_SlideKitchenWindow_Frame**: For an opening of 0.80 x 0.70 m. The left half is fixed, the right sash slides behind it, so nothing swings into a narrow lane or over a worktop.
* **ORRA-0548_SlideKitchenWindow_Sash**: Slides 0.31 m to the left (-X).
* **ORRA-0548_SlideKitchenWindow_AwningShutter**: Top-hung louvred shutter. Turn it about X by -50 degrees: it then stands off as a sun roof on the two stays.
* **ORRA-0548_SlideKitchenWindow_Stay**: Stay of the awning shutter, two per window. 28 degrees about -X = shutter open; upright against the wall when it is shut.
* **ORRA-0549_ArchedDisplayWindow**: Shop window for an opening of 2.30 x 1.95 m, sill 0.50 m. Stands flat in the wall, for lanes where the canted ORRA-0049 would stick out 0.46 m. Display board and one step behind the glass. Clear glass: Nanite off, 2 automatic LODs.
* **ORRA-0550_SlimClerestory_Frame**: Riveted-iron look, 40 mm bars, for a round-headed opening of 0.55 x 1.90 m as in the narrow chapel. One column of lights; the middle one turns on upright pins. ORRA-0050 is a timber window with two columns and a hopper on top.
* **ORRA-0550_SlimClerestory_TurnSash**: Turns about Z by up to +80 degrees: right edge into the room, left edge to the street. The other direction is blocked by the stops.
* **ORRA-0551_PortLight_Ring**: Cast ring for a round opening of 0.70 m, as in the narrow town houses. ORRA-0051 is a timber ring for 0.80 m whose light turns on a level axle.
* **ORRA-0551_PortLight_Leaf**: Brass light with crossed bars. Opens outwards about Z by up to -140 degrees.
* **ORRA-0552_TallLeadedWindow**: Fixed light for the round-headed opening of 0.75 x 2.10 m in the stone chapel. No mullion: one tall field of oblong panes in a running bond, a border of sea-green and amber glass, four saddle bars. ORRA-0052 has two lights with diamond panes.
* **ORRA-0553_BoxSashWindow_Frame**: Box frame for the most common narrow opening, 0.90 x 1.10 m. Two sashes slide up and down past each other: nothing swings, so it works behind closed shutters and above a flower box. ORRA-0053 has two side-hung casements.
* **ORRA-0553_BoxSashWindow_Upper**: Outer sash with four panes and small horns. Slides down by up to 0.40 m.
* **ORRA-0553_BoxSashWindow_Lower**: Inner sash with two panes, two brass lifts and a brass fastener. Slides up by up to 0.36 m.
* **ORRA-0554_FoldShutter_LeftFirst**: First leaf of the left side, hangs on two wall pins ORRA-0554_FoldShutter_WallPin. Modelled open; +180 degrees about Z closes it. Folded up, one side needs 0.24 m of wall beside the window; the undivided leaf ORRA-0054 needs 0.50 m.
* **ORRA-0554_FoldShutter_LeftSecond**: Second leaf of the left side. Attach it to the `fold` point of the first leaf: 0 degrees = folded onto it, -180 degrees = closed.
* **ORRA-0554_FoldShutter_RightFirst**: First leaf of the right side, hangs on two wall pins ORRA-0554_FoldShutter_WallPin. Modelled open; -180 degrees about Z closes it. Folded up, one side needs 0.24 m of wall beside the window; the undivided leaf ORRA-0054 needs 0.50 m.
* **ORRA-0554_FoldShutter_RightSecond**: Second leaf of the right side. Attach it to the `fold` point of the first leaf: 0 degrees = folded onto it, +180 degrees = closed.
* **ORRA-0554_FoldShutter_WallPin**: Screwed plate with a hinge pin 52 mm in front of the wall, two per hanging leaf; fits every shutter of rows 0554, 0555, 1054 and 1055. Strap heights: see the `pin` rows of the README.
* **ORRA-0555_IronShutter_Left**: Left leaf with the cover strip. Sheet iron on flat bars, for stores and boiler rooms. ORRA-0055 is a pair of plank leaves with a loose bar.
* **ORRA-0555_IronShutter_Right**: Right leaf with the rod lock: it closes first, the rod reaches 22 mm below the leaf into the sill and 10 mm above it. Sheet iron on flat bars, for stores and boiler rooms. ORRA-0055 is a pair of plank leaves with a loose bar.
* **ORRA-0556_FinBlind_Frame**: Frame in the plane of the wall for an opening of 0.90 x 1.10 m; the window sits behind it. Nine upright fins turn on brass pins: they shut out the low sun and still let you look along the street. ORRA-0056 has 17 level blades.
* **ORRA-0556_FinBlind_Fin**: Use it nine times. Modelled at 0 degrees; turn all fins by the same angle about Z: 8 degrees = closed, neighbours lap by 11 mm, 80 degrees = open, either way. At less than 5 degrees they would touch. The crank points into the room.
* **ORRA-0556_FinBlind_LinkBar**: Joins the nine fins. When the fins stand at angle a it moves from the pin line by -30 mm x sin a along X and 30 mm x cos a into the room.
* **ORRA-0557_PlanterBasket**: Fits under narrow windows from 0.70 m: hang it 0.12 m below the sill. Bolted to the wall, 0.28 m deep, coir lining. ORRA-0057 is a wooden box of 1.00 m on a ledge.
* **ORRA-0558_RoofLight_Kerb**: Timber kerb with lead aprons for a roof opening of 0.50 x 1.00 m between two rafters. Turn the whole piece to the pitch of the roof (about X). Aprons cover 0.15 m at the sides, 0.19 m below.
* **ORRA-0558_RoofLight_Sash**: Iron sash with six lapped panes. Turn it about X by up to -35 degrees to open: the lower edge rises, the curved arm holds it. Clear glass: Nanite off, 2 automatic LODs.
* **ORRA-0559_TwistGrille**: Flat grille inside the reveal, 0.05 m behind the wall face: nothing sticks out into a narrow lane and shutters can still close in front of it. Clear gaps 0.13 m. ORRA-0059 is a bellied basket in front of the wall.
* **ORRA-0560_RowTransom_Frame**: Fits over the doors of 1.12 m width. One sash across the whole width hangs on the head. ORRA-0060 has three parts and turns in the middle.
* **ORRA-0560_RowTransom_Sash**: Five small lights in one sash. Turn it about X by up to -40 degrees: the lower edge swings out into the street, rain runs off outside.
* **ORRA-1041_SideLightDoor_Frame**: Frame for an opening of 1.50 x 2.20 m, planned for a double door: a post divides it into a leaf of 0.87 m and a fixed light of 0.41 m that brings daylight into the hall.
* **ORRA-1041_SideLightDoor_Leaf**: Two layers of planks: lying outside, upright inside, clenched with iron bolts. Brass knob, letter flap and knocker. Opens outwards by up to 110 degrees.
* **ORRA-1042_CartDoor_Frame**: Frame for a cart opening of 2.50 x 2.75 m with a stone sill in three pieces and two cast wheel guards on the wall face; the guards reach 0.30 m below the floor, for a lower street. Without the arch; for the arched 2.50 x 2.95 m opening of the harbour warehouse a stone lintel is needed above it.
* **ORRA-1042_CartDoor_LeafLeft**: Left leaf with cover strip; two long bolts inside. Four panes above. Opens outwards by up to 105 degrees.
* **ORRA-1042_CartDoor_LeafRight**: Right leaf with the opening for the wicket, 0.75 x 1.80 m, step 0.17 m. Four panes above. Opens outwards by up to 105 degrees.
* **ORRA-1042_CartDoor_Wicket**: Wicket for people, so the big leaves can stay shut. Attach it to CartDoor_LeafRight at the `wicket` point. Opens outwards by up to 100 degrees.
* **ORRA-1043_FanLightDoor_Frame**: Frame for the segment-arched opening of 1.90 x 2.70 m, rise 0.40 m, of the wide merchant house: one leaf in the middle, two fixed side lights and a fan with six fields over the transom.
* **ORRA-1043_FanLightDoor_Leaf**: Varnished timber leaf: one broad raised panel below, two round-headed ones above, big brass knob in the middle and a brass kicking plate. Opens outwards by up to 110 degrees.
* **ORRA-1044_BarrelHatch_Kerb**: Loading hatch of an inn or store, 2.00 x 1.60 m outside, 1.64 x 1.24 m clear, kerb 0.34 m high. It stands free in the yard or in front of a wall. Two skids for casks lead down; shaft lining to 0.67 m depth, the cellar is not part of it.
* **ORRA-1044_BarrelHatch_Lid**: Use the mesh twice, the second one turned by 180 degrees about Z for the left side. Turn it about its own Y axis by +78 degrees to open; the two iron weights then hang beside the kerb and hold it.
* **ORRA-1045_PartingDoor_Rail**: Flat iron rail 5.34 m long on turned stand-offs, for an opening of 2.50 x 2.75 m. Each side needs 1.35 m of free wall, and the wheels reach 3.16 m above the floor: check the string course or the eaves above. The guide stone in the middle reaches 0.30 m below the floor.
* **ORRA-1045_PartingDoor_LeafLeft**: Left leaf. Slides 1.30 m along -X; carries the cover strip. Eight panes under an arched head, crossed flat iron over upright boards.
* **ORRA-1045_PartingDoor_LeafRight**: Right leaf. Slides 1.30 m along +X. Eight panes under an arched head, crossed flat iron over upright boards.
* **ORRA-1046_SeatPortal**: Turns an arched opening of 2.50 x 2.95 m, rise 0.35 m, into a door place of 1.12 x 2.20 m with a stone seat on each side. The seats are 0.46 m wide and stand 0.22 m out into the street; their top is 0.33 m above the floor, so 0.48 m above a street that lies 0.15 m lower. Their base reaches 0.30 m below the floor. The door frame goes on the `door` point, 9 cm further back than usual: its back then stands 8 mm out of a wall of 0.30 m.
* **ORRA-1047_PostHoodFrame**: Stands in front of an opening of 1.90 x 2.35 m: two posts on stone feet that reach 0.30 m below the floor, curved brackets and a gabled copper hood 2.60 m wide that keeps 0.59 m in front of the door dry. ORRA-0047 is a flat surround without a roof. Needs 1.0 m of plain wall above the opening.
* **ORRA-1048_OffsetKitchenWindow_Frame**: For an opening of 1.10 x 1.20 m. The post stands off the middle: a big fixed light with six panes for the worktop, a narrow casement beside it for steam. ORRA-0048 is a small fixed window of 0.70 x 0.70 m with an even pair of shutters.
* **ORRA-1048_OffsetKitchenWindow_Casement**: Narrow casement, opens outwards about Z by up to +95 degrees while the right shutter is open.
* **ORRA-1048_OffsetKitchenWindow_ShutterLeft**: Wide left leaf over the fixed light, louvres in two columns. Opens flat against the wall (-176 degrees about Z).
* **ORRA-1048_OffsetKitchenWindow_ShutterRight**: Narrow right leaf over the casement. Opens flat against the wall (+176 degrees about Z).
* **ORRA-1049_GlassCaseWindow**: Show case of riveted green iron and glass in front of an opening of 2.60 x 1.95 m, sill 0.55 m. It is 2.76 m wide, stands 0.49 m out into the street and carries its own sloping glass roof; needs 0.30 m of plain wall above the opening. Clear glass: Nanite off, 2 automatic LODs.
* **ORRA-1050_BroadClerestory_Frame**: Iron window for the segment-arched opening of 1.30 x 2.30 m, rise 0.45 m, of the hall and workshop fronts: three columns, five rows, two riveted flat columns. The outer lights of the third row are vents that lean into the room.
* **ORRA-1050_BroadClerestory_Vent**: Bottom-hung vent, used twice. Turn it about X by up to -30 degrees: the upper edge leans into the room. A pole with a hook reaches the ring.
* **ORRA-1051_HalfRoundWindow_Frame**: For a round opening of 0.90 m. A straight post in the middle makes it possible to hang two half-round casements: they open like the wings of a book. ORRA-0051 turns on a level axle, ORRA-0551 hangs on one side.
* **ORRA-1051_HalfRoundWindow_LeafLeft**: Half-round casement, three panes. Opens outwards about Z by up to +82 degrees; then both leaves stand back to back in front of the post.
* **ORRA-1051_HalfRoundWindow_LeafRight**: Half-round casement, three panes. Opens outwards about Z by up to -82 degrees; then both leaves stand back to back in front of the post.
* **ORRA-1052_SunriseLeadedWindow**: Fixed window for the arched opening of 1.40 x 2.50 m, rise 0.50 m. Three equal lights with long hexagonal panes under a strong transom; above it one fan of leaded rays around an amber half disc. ORRA-0052 has two lights with diamond panes, ORRA-0552 one with a coloured border.
* **ORRA-1053_TripleCasement_Frame**: For an opening of 1.40 x 1.30 m: fixed light in the middle, a casement on each side, seven small lights above the transom. Bare weathered timber.
* **ORRA-1053_TripleCasement_LeafLeft**: Left casement. Opens outwards about Z by up to -95 degrees.
* **ORRA-1053_TripleCasement_LeafRight**: Right casement. Opens outwards about Z by up to +95 degrees.
* **ORRA-1054_FlapShutter_Left**: Left leaf for an opening of 1.40 m, three straps. Open: -176 degrees about Z. The lower field holds a separate flap that can be pushed out while the leaf is shut.
* **ORRA-1054_FlapShutter_Right**: Right leaf for an opening of 1.40 m, three straps. Open: +176 degrees about Z. The lower field holds a separate flap that can be pushed out while the leaf is shut.
* **ORRA-1054_FlapShutter_PushFlap**: Louvred flap in the lower field of the shutter, used twice. Turn it about X by up to -45 degrees relative to the leaf: the lower edge swings out for a look down into the street.
* **ORRA-1055_QuarterShutter_UpperLeft**: Upper left leaf, louvred: open it alone and the room stays screened from the street. Open: -176 degrees about Z.
* **ORRA-1055_QuarterShutter_UpperRight**: Upper right leaf, louvred: open it alone and the room stays screened from the street. Open: +176 degrees about Z.
* **ORRA-1055_QuarterShutter_LowerLeft**: Lower left leaf, closed panels with a drip strip on top. Open: -176 degrees about Z.
* **ORRA-1055_QuarterShutter_LowerRight**: Lower right leaf, closed panels with a drip strip on top. Open: +176 degrees about Z.
* **ORRA-1056_SlatRoller_Head**: Head box with a scalloped valance for a window of 1.40 m, cord and brass cleat on the right. Hang ONE of the two blinds on the `blind` point: let down or rolled up.
* **ORRA-1056_SlatRoller_Down**: State let down: 36 slats on three pairs of cords, 1.36 m high, hangs 40 mm in front of the wall. Do not show it together with the rolled-up state.
* **ORRA-1056_SlatRoller_Up**: State rolled up: the same slats as a roll that hangs in the loops of the cords under the head box.
* **ORRA-1057_StepLedge**: Ledge with two steps for the wide windows from 1.30 m: hang it so that the upper board lies about 0.15 m below the sill. Ten clay pots, riveted iron brackets, rail on three sides, 0.38 m deep.
* **ORRA-1058_GlassRoofField_Vented**: Field of 2.00 x 2.00 m for greenhouses, market halls and yard roofs: riveted ribs every 0.50 m, lapped panes, raised kerb for a vent of 1.00 x 0.63 m. Turn it to the roof pitch about X; it also works from 15 degrees. ORRA-0058 is a light panel of 1.00 x 2.00 m without a vent. Clear glass: Nanite off, 2 automatic LODs.
* **ORRA-1058_GlassRoofField_VentFlap**: Vent flap with three panes; two curved arms with pins and a bar to push it up. Turn it about X by up to -35 degrees to open. Clear glass: Nanite off, 2 automatic LODs.
* **ORRA-1059_Balconet**: Railing for a window of 1.40 m that opens inwards or slides; handrail 0.63 m above the sill, 0.20 m deep. Guards the opening without bars over the glass. Casements that open outwards do not fit behind it.
* **ORRA-1060_RayTransom_Frame**: Stands over double doors of 1.90 m under a segment arch, rise 0.40 m. Seven rays around a half disc; the middle ray opens. ORRA-1043 has its fan light in one frame with the door.
* **ORRA-1060_RayTransom_Sash**: Middle ray of the fan. Turn it about X by up to -25 degrees: the upper edge leans into the room.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_GlassAmber | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlassSeaGreen | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 63 passed clean, 27 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0543_FrenchDoor_LeafLeft: pivot: origin is 0.017 m outside the bounds
* ORRA-0543_FrenchDoor_LeafRight: pivot: origin is 0.016 m outside the bounds
* ORRA-0545_TelescopeDoor_Leaf: pivot: origin is 0.014 m outside the bounds
* ORRA-0548_SlideKitchenWindow_Sash: pivot: origin is 0.012 m outside the bounds
* ORRA-0549_ArchedDisplayWindow: pivot: origin is 0.015 m outside the bounds
* ORRA-0550_SlimClerestory_Frame: pivot: origin is 0.040 m outside the bounds
* ORRA-0551_PortLight_Ring: pivot: origin is 0.098 m outside the bounds
* ORRA-0552_TallLeadedWindow: pivot: origin is 0.035 m outside the bounds
* ORRA-0553_BoxSashWindow_Frame: pivot: origin is 0.045 m outside the bounds
* ORRA-0556_FinBlind_Frame: pivot: origin is 0.015 m outside the bounds
* ORRA-0559_TwistGrille: pivot: origin is 0.034 m outside the bounds
* ORRA-0560_RowTransom_Frame: pivot: origin is 0.086 m outside the bounds
* ORRA-1041_SideLightDoor_Leaf: pivot: origin is 0.018 m outside the bounds
* ORRA-1043_FanLightDoor_Leaf: pivot: origin is 0.017 m outside the bounds
* ORRA-1045_PartingDoor_LeafLeft: pivot: origin is 0.016 m outside the bounds
* ORRA-1045_PartingDoor_LeafRight: pivot: origin is 0.016 m outside the bounds
* ORRA-1048_OffsetKitchenWindow_Casement: pivot: origin is 0.072 m outside the bounds
* ORRA-1050_BroadClerestory_Frame: pivot: origin is 0.040 m outside the bounds
* ORRA-1051_HalfRoundWindow_Frame: pivot: origin is 0.116 m outside the bounds
* ORRA-1052_SunriseLeadedWindow: pivot: origin is 0.035 m outside the bounds
* ORRA-1053_TripleCasement_Frame: pivot: origin is 0.045 m outside the bounds
* ORRA-1053_TripleCasement_LeafLeft: pivot: origin is 0.074 m outside the bounds
* ORRA-1053_TripleCasement_LeafRight: pivot: origin is 0.074 m outside the bounds
* ORRA-1056_SlatRoller_Head: texel_density: M_BM_RopeFibre: 4.03x the density its 0.125 m tile implies
* ORRA-1056_SlatRoller_Down: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-1056_SlatRoller_Up: texel_density: M_BM_RopeFibre: 4.66x the density its 0.125 m tile implies
* ORRA-1060_RayTransom_Frame: pivot: origin is 0.090 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Tests of the finished FBX files

`python fit_test.py` sets every frame into a wall opening of the named size and moves every part through its range against the finished files; it needs `bpy` and `tools/` beside this folder. Report:
`validation/fit_report.json`. `python loose_parts.py` lists parts that touch nothing (run it from the folder above).

* **Openings:** no frame touches its wall except on purpose: the stop ring of the iron windows 0550 and 1050 laps up to 9 mm over the arch stones, the twisted bars of 0559 and the wheel guards of 1042 are let
  into the wall.
* **Moving parts:** all ranges in the table above are free. The only contact is the rod of `IronShutter_Right`, which stands in the sill while it is shut.
* **Light:** straight rays through every filled opening. What is left are single points of light at the corners of mouldings. Gaps left on purpose: 15 mm under the leaves of 1042; around the frame of 0556,
  where the window behind closes the opening; the open pieces 0546, 0559 and 1046.
* **Faces turned the wrong way:** none, by the orientation test.
* **Loose parts:** what the script still names is meant to be so. Floor guides (0545, 1045), end stops (1045), shutter pins on the house wall (0548, 1048) and the sill stone in the floor of 1046 have no
  contact with the rest of their mesh because wall or floor holds them. Everything else is a joint of up to 7 mm. 0557 and 1057 are left out of this test: plants have too many separate leaves.

## Known weak points

* Nothing here has been seen in Unreal.
* Behind the windows there is no room and no curtain. With see-through glass you look into the bare house.
* The leaded windows 0552 and 1052 are the heaviest windows: every pane is its own piece of glass between lead bars.
* 1042 has no arch. For the arched opening of 2.50 x 2.95 m of the harbour warehouse a straight stone lintel is missing.
* 1045 is 3.16 m high with its wheels. Check string courses, awnings and eaves above it.
* 1046 pushes the door 9 cm further back than usual; the back of the door frame then stands 8 mm out of a wall of 0.30 m.
* 1047 and 1049 need plain wall above the opening (1.0 m and 0.30 m). They do not fit under a low string course.
* 1048: the casement only opens while the right shutter is open. 1055: the lower leaves open only after the upper ones, their drip strip laps over the joint.
* 0556: the fins need one common angle. The link bar has to be moved with them, see its note.
* 1056 has two states, no rolling movement. 0554 needs two linked turns; the second leaf hangs on the first.
* The shaft under 0544 and 1044 ends at 0.62 and 0.67 m. The cellar below is not modelled.
* The plants of 0557 and the ten pots of 1057 are part of the mesh and always the same. Turn or mix them on long fronts.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0545_TelescopeDoor_Track`: on the board behind the track, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the head board of `0545_TelescopeDoor_Track` (18 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0545_TelescopeDoor_Track` 7 mm less deep and 7 mm lower.
