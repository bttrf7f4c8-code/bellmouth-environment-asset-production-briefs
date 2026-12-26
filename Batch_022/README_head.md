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
