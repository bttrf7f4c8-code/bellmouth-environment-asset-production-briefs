# Batch_020 - Roofs, rainwater, balconies, galleries and stairs, narrow and wide

Catalog rows **ORRA-0521 to ORRA-0540** (variant V2, narrow bay and tighter supports, `P1_Map_Core`) and **ORRA-1021 to ORRA-1040** (variant V3, wide span and larger support
spacing, `P2_Map_Variation`): 40 assets and 27 companion pieces (gable ends, end caps, corners, leaves), 67 meshes. They are the narrow and wide sisters of `ORRA-0021` to `0040` (Batch_008).

Every one has its own structure: other spans, other timber, another way of carrying the load. None is a scaled copy of the first version.

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Same axes as Batch_008. Roofs: x runs along the eave, y = 0 is the front wall face, y grows inwards, **z = 0 is the wall head**. Balconies, galleries and stairs: wall face at
  y = 0, street side -Y (Unreal: +Y), z = 0 is the finished floor, the street lies at z = -0.15.
* **The storey above ORRA-0507 and ORRA-1007** (Batch_019) is here. Put the wall ring on the house at z = 3.0, then the roof on the ring:
  * 0507: `KneeWall3x9` at (0, 0, 3.0); `SteepBay` four times at (3, 2.375 n, 4.5), turned +90 degrees (**Unreal yaw -90**); `SteepGable` at (3, 0, 4.5) with +90 and at (0, 9.5, 4.5) with
    -90 degrees. The ridge runs away from the street. Or use the roof terrace `TerraceHood` at (0, 0, 3.0) instead of ring and roof.
  * 1007: `KneeWall7x8` at (0, 0, 3.0); `ShedDormer7m` at (0, 0, 4.1); `ORRA-0021 GableEnd` (Batch_008) at (0, 0, 4.1) and turned by 180 degrees at (7, 8, 4.1). Or the terrace
    `TerracePergola` at (0, 0, 3.0).
* **Repeating bays** join end to end along +X: 0521 (2.375 m), 0522 (2 m), 0524 (2.5), 0526 (2), 0537 (2.5), 1021 (7), 1022 (6), 1023 mid (5), 1024 (6), 1026 (5), 1037 (5). Each needs its end piece.
  End pieces marked "mirrored" in the notes need scale X = -1 on the other side, not a turn.
* **Slopes.** The steep parts 0527, 0533, 0534 fit only the 52 degree roof 0521. The parts 1027, 1033, 1034 fit every 38 degree roof (0021, 0031 and 1021). Their lead aprons are shaped for that slope.
* **Gutters.** All gutters use the axis of ORRA-0028, 68 mm in front of the fascia, so a roof keeps its connection points. The three sections differ: do not mix them in one run.
* Connection points are in `manifest.json` under `snap.connections`, in metres, with the direction pointing out of the piece.

## Sizes
| Row | Narrow (V2) | Wide (V3) |
|---|---|---|
| 21 Clay gable roof | 3 m span, 52 deg, flat tiles, rafter pairs every 0.40 m with collars, no purlins; stepped gable with hoist beam; wall ring 1.5 m | 8 m span, 7 m bay, 38 deg, long shed dormer with four windows; wall ring 1.1 m |
| 22 Standing seam roof | bent copper canopy 2 m on two iron brackets | 5 m lean-to, 6 m bay without a post, two glued beams, rooflight |
| 23 Shallow hip roof | pavilion roof 4 x 4 m, slates, four hips on one post-free frame | 10 m deep hall, hipped end with a small vent gable, 5 m middle bay |
| 24 Sawtooth roof | 2.5 m tooth, 6 m across, clay tiles, posts every 0.74 m | 6 m tooth, 12 m across, timber and iron girder behind the glass, sheet metal |
| 25 Flat parapet roof | terrace 3 x 9.5 m, boarded stair hood with a copper roof, pierced clay parapet | terrace 7 x 8 m, iron rails between piers, pergola on four posts |
| 26 Curved slate roof | pointed bow, 4 m span, 3.1 m high, ribs every 0.40 m; brick gable | low bow, 10 m span, laminated arches 2.5 m apart with iron ties, lead crown; gable with fan window |
| 27 Ridge | short tiles with combs for 52 deg; end with spike | raised ventilating ridge for 38 deg; boarded end |
| 28 / 29 Gutter, corners | hollowed timber trough, straps every 0.40 m; outlet, stop, two corners | lead-lined box 0.27 m wide on consoles 1.5 m apart; outlet, stop, two corners |
| 30 Downspout | square lead pipe 58 mm, clips every 0.7 m, throat stone; neck, 3 m pipe | cast pipe 160 x 115 mm, collars every 1.5 m, boot and grate; hopper, 3 m pipe |
| 31 Truss | king post, 5 m, one every 1.2 to 1.5 m | trussed rafters with iron rods, 12 m, one every 4 to 6 m |
| 32 Roof lantern | six-sided, 0.92 m, glass roof, spike | monitor 2.4 x 4.4 m, solid roof, louvred ridge |
| 33 Chimney | one flue, 0.47 m square, brick, for 52 deg | six flues, 0.58 x 2.48 m, plaster with stone corners, for 38 deg |
| 34 Roof vent | round neck with a turning bent hood, for 52 deg | louvred vent 2.6 m long, for 38 deg |
| 35 Timber balcony | 1.6 x 0.75 m, five double joists, sawn boards | 5 x 1.5 m on three long struts, crossed panels |
| 36 Stone balcony | half oval 1.64 x 0.86 m on one stacked corbel, iron rail | 4.2 x 1.25 m, four scrolled consoles, turned balusters |
| 37 Gallery | 1.4 m deep, turned posts every 1.25 m, sawn arches, sheet metal, clay floor | 3 m deep, one heavy post every 5 m, clay tiles, stone floor |
| 38 Gallery screen | two folding leaves with woven laths for 1.25 m | two fixed lattices and a sliding leaf for 5 m |
| 39 Timber stair | winding, 2.5 x 2.6 m, 18 risers of 0.175 | two flights along the wall to one platform, 13 m of wall |
| 40 Stone stair | treads that grow out of the wall, 6.1 m of wall | 3 m wide, straight out, half landing, side walls with recesses |

All stairs and balconies are made for an upper floor 3.0 m above the ground floor, 3.15 m above the street.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0521_ClayGableRoof_SteepBay | primary | 2.41 x 3 x 1.97 | 2.38 x 0 x 0 | 16,800 | 4 | front left corner of the bay: x = 0 on the bay line, y = 0 on the outer face of one side wall, z = 0 on the wall head |
| ORRA-0521_ClayGableRoof_SteepGable | companion | 1.48 x 3.11 x 2.18 | one-off | 5,680 | 7 | same corner as the bay it closes: x = 0 on the bay line, z = 0 wall head |
| ORRA-0521_ClayGableRoof_KneeWall3x9 | companion | 3.01 x 9.65 x 1.51 | one-off | 4,410 | 4 | front left corner of the plan of ORRA-0507: x = 0, y = 0 front wall face, z = 0 on its wall head |
| ORRA-0522_SeamMetalRoof_BracketCanopy | primary | 2 x 1.37 x 1.41 | 2 x 0 x 0 | 4,507 | 6 | wall face at the bay line, z = 0 at the eave |
| ORRA-0523_ShallowHipRoof_Pavilion4x4 | primary | 5.27 x 5.27 x 2.05 | one-off | 20,056 | 4 | front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head |
| ORRA-0524_SawtoothRoof_NarrowBay2m5 | primary | 2.65 x 6.26 x 1.82 | 2.5 x 0 x 0 | 23,286 | 5 | front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head |
| ORRA-0524_SawtoothRoof_NarrowEndEave | companion | 0.15 x 6.2 x 0.22 | one-off | 1,358 | 1 | same corner as the last bay, x = 0 in its valley gutter |
| ORRA-0525_FlatParapetRoof_TerraceHood | primary | 3.1 x 9.76 x 2.58 | one-off | 30,114 | 15 | front left corner of the house: x = 0, y = 0 on the wall faces, z = 0 on the wall head (3.0 m above the floor of ORRA-0507) |
| ORRA-0525_FlatParapetRoof_HoodDoor | companion | 0.73 x 0.08 x 1.83 | one-off | 1,278 | 1 | hinge line at the bottom edge |
| ORRA-0526_CurvedSlateRoof_PointedBay2m | primary | 2.04 x 4.55 x 3.57 | 2 x 0 x 0 | 8,566 | 12 | front left corner of the bay: y = 0 front wall face, z = 0 wall head |
| ORRA-0526_CurvedSlateRoof_PointedGable | companion | 0.49 x 4.55 x 3.58 | one-off | 5,044 | 2 | same corner as the bay it closes |
| ORRA-0527_RidgeCap_NarrowComb2m | primary | 2.03 x 0.34 x 0.34 | 2 x 0 x 0 | 2,816 | 1 | start of the strip on the ridge line of the roof (point `ridge` of ORRA-0521) |
| ORRA-0527_RidgeCap_NarrowSpike | companion | 0.33 x 0.33 x 0.9 | one-off | 2,316 | 2 | outer end on the ridge line; the tile runs along +X |
| ORRA-0528_RainGutter_TimberTrough2m | primary | 2 x 0.14 x 0.17 | 2 x 0 x 0 | 1,060 | 1 | start of the piece, middle of the channel at rim height (point `gutter_front` of the roofs) |
| ORRA-0528_RainGutter_TroughOutlet | companion | 0.5 x 0.14 x 0.24 | 0.5 x 0 x 0 | 852 | 1 | start of the piece, middle of the channel at rim height |
| ORRA-0528_RainGutter_TroughStop | companion | 0.14 x 0.14 x 0.17 | one-off | 268 | 1 | joint with the gutter, middle of the channel at rim height |
| ORRA-0529_RainGutter_TroughOutsideCorner | primary | 0.57 x 0.57 x 0.17 | one-off | 568 | 2 | crossing of the two gutter axes at rim height |
| ORRA-0529_RainGutter_TroughInsideCorner | companion | 0.57 x 0.57 x 0.17 | one-off | 568 | 2 | crossing of the two gutter axes at rim height |
| ORRA-0530_Downspout_SquareLeadShoe | primary | 0.23 x 0.8 x 1.68 | one-off | 610 | 2 | wall face on the pipe axis at floor level; the street is 0.15 m lower |
| ORRA-0530_Downspout_SquareNeck | companion | 0.23 x 0.49 x 1.07 | one-off | 512 | 3 | wall face at the pipe joint |
| ORRA-0530_Downspout_SquarePipe3m | companion | 0.22 x 0.11 x 3 | 0 x 0 x 3 | 760 | 1 | wall face at the lower joint |
| ORRA-0531_TimberTruss_KingPost5m | primary | 0.29 x 4.91 x 1.77 | one-off | 3,488 | 4 | middle of the truss at the front wall face, z = 0 wall head |
| ORRA-0532_RoofLantern_Hexagon | primary | 1.45 x 1.26 x 2.01 | one-off | 5,010 | 2 | centre of the kerb on the roof surface |
| ORRA-0533_ChimneyStack_SlimBrick | primary | 0.69 x 0.75 x 3.06 | one-off | 12,066 | 3 | centre of the stack on the ridge line (point `ridge` of ORRA-0521) |
| ORRA-0534_RoofCowl_RoundNeck | primary | 0.64 x 0.65 x 1.28 | one-off | 2,012 | 2 | centre on the ridge line of a 52 degree roof (point `ridge` of ORRA-0521) |
| ORRA-0534_RoofCowl_ElbowHood | companion | 0.73 x 0.34 x 0.53 | one-off | 2,804 | 2 | turning axis at the top of the neck |
| ORRA-0535_TimberBalcony_NarrowBoarded | primary | 1.6 x 0.99 x 1.61 | one-off | 8,312 | 5 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-0536_StoneCorbelBalcony_BowFront | primary | 1.67 x 0.89 x 1.96 | one-off | 10,513 | 10 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-0537_TimberGallery_NarrowBay2m5 | primary | 2.5 x 1.67 x 3.36 | 2.5 x 0 x 0 | 10,823 | 5 | wall face at the bay line, z = 0 finished floor (street 0.15 m lower) |
| ORRA-0537_TimberGallery_NarrowEnd | companion | 0.34 x 1.67 x 3.36 | one-off | 3,904 | 4 | same corner as the bay it closes |
| ORRA-0538_GalleryScreen_FoldingLeaf | primary | 0.56 x 0.05 x 1.99 | one-off | 3,724 | 1 | hinge line at floor level; the leaf runs along +X, its outside looks to -Y |
| ORRA-0538_GalleryScreen_FoldingOuterLeaf | companion | 0.56 x 0.05 x 1.99 | one-off | 3,928 | 1 | hinge line at floor level; the leaf runs along +X, its outside looks to -Y |
| ORRA-0539_TimberStair_Winding | primary | 2.57 x 2.58 x 4.42 | one-off | 15,428 | 42 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-0540_StoneStair_WallTreads | primary | 6.15 x 1.41 x 4.16 | one-off | 7,552 | 24 | wall face in the middle of the upper platform, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-1021_ClayGableRoof_ShedDormer7m | primary | 7.05 x 9.02 x 3.73 | 7 x 0 x 0 | 85,622 | 9 | front left corner of the bay: x = 0 on the bay line, y = 0 on the front wall face, z = 0 on the wall head |
| ORRA-1021_ClayGableRoof_KneeWall7x8 | companion | 7.01 x 8.15 x 1.11 | one-off | 7,510 | 4 | front left corner of the plan of ORRA-1007: x = 0, y = 0 front wall face, z = 0 on its wall head |
| ORRA-1022_SeamMetalRoof_ClearSpan6m | primary | 6 x 5.44 x 1.79 | 6 x 0 x 0 | 11,270 | 4 | front left corner: x = 0 bay line, y = 0 outer face of the low front wall, z = 0 wall head |
| ORRA-1022_SeamMetalRoof_ClearSpanEnd | companion | 0.45 x 5.46 x 1.03 | one-off | 3,282 | 2 | same corner as the bay it closes |
| ORRA-1023_ShallowHipRoof_GabletEnd10m | primary | 5.91 x 11.74 x 2.86 | one-off | 18,868 | 6 | front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head |
| ORRA-1023_ShallowHipRoof_GabletMid5m | companion | 5.06 x 11.66 x 2.87 | 5 x 0 x 0 | 13,460 | 4 | front left corner of the bay, z = 0 wall head |
| ORRA-1024_SawtoothRoof_WideBay6m | primary | 6.09 x 12.23 x 3.4 | 6 x 0 x 0 | 41,438 | 5 | front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head |
| ORRA-1024_SawtoothRoof_WideEndEave | companion | 0.15 x 12.2 x 0.22 | one-off | 2,010 | 1 | same corner as the last bay, x = 0 in its valley gutter |
| ORRA-1025_FlatParapetRoof_TerracePergola | primary | 7.12 x 8.33 x 2.87 | one-off | 26,860 | 26 | front left corner of the house: x = 0, y = 0 on the wall faces, z = 0 on the wall head (3.0 m above the floor of ORRA-1007) |
| ORRA-1026_CurvedSlateRoof_SegmentBay5m | primary | 5.02 x 10.88 x 2.7 | 5 x 0 x 0 | 22,616 | 14 | front left corner of the bay: y = 0 front wall face, z = 0 wall head |
| ORRA-1026_CurvedSlateRoof_SegmentGable | companion | 0.53 x 10.86 x 2.72 | one-off | 9,004 | 2 | same corner as the bay it closes |
| ORRA-1027_RidgeCap_VentRidge3m | primary | 3 x 0.75 x 0.48 | 3 x 0 x 0 | 2,354 | 1 | start of the strip on the ridge line of the roof (point `ridge` of ORRA-0021 and 1021) |
| ORRA-1027_RidgeCap_VentEndCap | companion | 0.48 x 0.88 x 0.79 | one-off | 1,038 | 2 | joint with the strip lies at x = 0.40; outer end at x = 0 on the ridge line |
| ORRA-1028_RainGutter_LeadBox3m | primary | 3 x 0.3 x 0.55 | 3 x 0 x 0 | 562 | 3 | start of the piece at rim height; the axis lies 68 mm in front of the fascia, as for ORRA-0028 |
| ORRA-1028_RainGutter_BoxOutlet | companion | 0.6 x 0.28 x 0.36 | 0.6 x 0 x 0 | 820 | 2 | start of the piece at rim height |
| ORRA-1028_RainGutter_BoxStop | companion | 0.23 x 0.28 x 0.23 | one-off | 148 | 1 | joint with the gutter at rim height |
| ORRA-1029_RainGutter_BoxOutsideCorner | primary | 0.98 x 0.98 x 0.55 | one-off | 438 | 2 | crossing of the two gutter axes at rim height |
| ORRA-1029_RainGutter_BoxInsideCorner | companion | 0.82 x 0.82 x 0.6 | one-off | 462 | 2 | crossing of the two gutter axes at rim height |
| ORRA-1030_Downspout_CastBootDrain | primary | 0.84 x 0.84 x 1.7 | one-off | 2,504 | 3 | wall face on the pipe axis at floor level; the street is 0.15 m lower |
| ORRA-1030_Downspout_HopperHead | companion | 0.48 x 0.57 x 1.03 | one-off | 1,080 | 3 | wall face at the pipe joint |
| ORRA-1030_Downspout_CastPipe3m | companion | 0.38 x 0.18 x 3 | 0 x 0 x 3 | 900 | 1 | wall face at the lower joint |
| ORRA-1031_TimberTruss_RodTied12m | primary | 0.43 x 11.81 x 3.05 | one-off | 7,372 | 5 | middle of the truss at the front wall face, z = 0 wall head |
| ORRA-1032_RoofLantern_Monitor2x4 | primary | 2.99 x 5.05 x 1.9 | one-off | 16,492 | 4 | centre of the kerb on the roof surface |
| ORRA-1033_ChimneyStack_PartyWallSix | primary | 0.8 x 2.84 x 3.27 | one-off | 11,220 | 3 | centre of the stack on the ridge line (point `ridge` of ORRA-0021 and 1021) |
| ORRA-1034_RoofCowl_RidgeVent | primary | 3.1 x 1.22 x 1.68 | one-off | 7,448 | 2 | centre on the ridge line of a 38 degree roof (point `ridge` of ORRA-0021 and 1021) |
| ORRA-1035_TimberBalcony_Wide5m | primary | 5 x 1.76 x 3.27 | one-off | 22,143 | 13 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-1036_StoneCorbelBalcony_Balustrade | primary | 4.23 x 1.27 x 2.28 | one-off | 30,740 | 9 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-1037_TimberGallery_WideBay5m | primary | 5.03 x 3.41 x 4.26 | 5 x 0 x 0 | 27,616 | 6 | wall face at the bay line, z = 0 finished floor (street 0.15 m lower) |
| ORRA-1037_TimberGallery_WideEnd | companion | 1.41 x 3.42 x 4.27 | one-off | 7,040 | 6 | same corner as the bay it closes |
| ORRA-1038_GalleryScreen_SlidingTrack | primary | 4.75 x 0.23 x 2.43 | 5 x 0 x 0 | 4,933 | 3 | middle of the gap between two posts, floor level, plane of the posts |
| ORRA-1038_GalleryScreen_SlidingLeaf | companion | 1.62 x 0.1 x 2.34 | one-off | 2,020 | 1 | middle of the leaf at floor level, hanging plane |
| ORRA-1039_TimberStair_DoubleFlight | primary | 12.96 x 1.92 x 4.58 | one-off | 32,850 | 20 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-1040_StoneStair_BroadLanding | primary | 4.8 x 8.29 x 4.37 | one-off | 21,504 | 39 | wall face in the middle of the upper platform, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |

### Notes per asset

* **ORRA-0521_ClayGableRoof_SteepBay**: Bay for a house 3.0 m wide whose gable faces the street; the ridge runs away from the street. 52 degrees, flat clay tiles, rafter pairs every 0.40 m with a collar each, no purlins. Repeats every 2.375 m along +X; four bays cover the 9.5 m of ORRA-0507. Stone kerb and lead gutter on each side wall: next to a neighbour of the same kind the two gutters share the wall line, on a free side the kerb is the finished edge. Collars at 0.98 m, so nobody stands upright without the wall ring (ORRA-0521 KneeWall).
* **ORRA-0521_ClayGableRoof_SteepGable**: Stepped gable for the narrow roof, 0.30 m thick, plastered, with stone copings and a hoist beam. It stands inside the first bay (x = 0 to 0.30). The round opening is 0.80 m and takes the round window ORRA-0051; it is empty without it. For the back of the house turn the piece by 180 degrees and put it at (9.5, 3, 0).
* **ORRA-0521_ClayGableRoof_KneeWall3x9**: Wall ring 3 x 9.5 m, 1.50 m high, for the row house ORRA-0507: with it the attic under the steep roof can be entered from the stair. Set it on the wall heads at z = 3.0. The roof bays and gables go 1.50 m higher, turned by +90 degrees (Blender) with their pivot on the point `roof_bay`. Side walls are blind party walls.
* **ORRA-0522_SeamMetalRoof_BracketCanopy**: Bent copper canopy 2 m long and 1.3 m deep for shop fronts and doors in narrow lanes, on two forged brackets 1 m apart; seams every 0.33 m. Repeats every 2 m along +X, both ends are finished. Hang the eave at 2.5 m or higher: the lowest point of the brackets is 0.62 m below it, at the wall. No posts, so the lane stays free.
* **ORRA-0523_ShallowHipRoof_Pavilion4x4**: Complete hipped roof for a square building 4 x 4 m (two 2 m wall panels a side): 24 degrees, narrow slates, 0.55 m eaves on bare rafter feet every 0.42 m, copper finial. Stone band under the eaves and boarded ceiling at the wall head are included.
* **ORRA-0524_SawtoothRoof_NarrowBay2m5**: Short tooth, 2.5 m along +X and 6 m across, for small workshops: tiled slope, almost upright glazing with eight lights, rafters every 0.49 m. Repeats every 2.5 m along +X; the low edge laps over the valley gutter of the next tooth, so the two edges are not meant to match. The glazing faces -X, away from the fixed sun. The last tooth needs ORRA-0524 EndEave. All lights are fixed. Underside open and modelled.
* **ORRA-0524_SawtoothRoof_NarrowEndEave**: Wall plate and fascia for the outer low side of the last bay of ORRA-0524; without it a slot stays open under the boards. A gutter fits on the point `gutter`.
* **ORRA-0525_FlatParapetRoof_TerraceHood**: Roof terrace for the row house ORRA-0507 (3 x 9.5 m), an alternative to its steep roof. A boarded hood with a copper roof covers the stair and lets out to the back; the passage beside it is 1.2 m wide. Clay paving falling to a scupper at the back, parapet 0.95 m plus tile coping, with two panels of half-round tiles set on edge at the front. Lies on the board floor of the house: no ceiling of its own. The door leaf is ORRA-0525 HoodDoor.
* **ORRA-0525_FlatParapetRoof_HoodDoor**: Turns about Z, opens outwards (0 to 100 degrees). Place it on the point `hood_door` of ORRA-0525.
* **ORRA-0526_CurvedSlateRoof_PointedBay2m**: Tall pointed bow roof for a building 4 m deep, 3.1 m high, bent ribs every 0.40 m with a collar at 2.28 m: a full attic storey under a narrow roof. The slope runs from 80 degrees at the wall to 34 at the ridge. Repeats every 2 m along +X; ORRA-0526 GableEnd closes it. Underside open and modelled.
* **ORRA-0526_CurvedSlateRoof_PointedGable**: Pointed brick gable 0.30 m thick with a round-headed window (fixed) and bent verge boards. For the other end turn it by 180 degrees and put it at (2 n, 4, 0).
* **ORRA-0527_RidgeCap_NarrowComb2m**: Eight short ridge tiles, 0.25 m each, for the 52 degree roof ORRA-0521; every second one carries a small comb. Repeats every 2 m along +X. Lay it over the plain ridge of the bay to dress it up.
* **ORRA-0527_RidgeCap_NarrowSpike**: Closed end tile with a tall turned spike for steep gables. For the other end turn it by 180 degrees.
* **ORRA-0528_RainGutter_TimberTrough2m**: Channel hollowed from a trunk, 0.13 m wide, in iron straps every 0.40 m, for cottages and lanes. Same axis as the copper gutter ORRA-0028, but do not mix the two in one run: the sections differ. Repeats every 2 m along +X.
* **ORRA-0528_RainGutter_TroughOutlet**: Half-metre piece with a lead spout through the bottom. ORRA-0530 SquareNeck hangs on the point `outlet`.
* **ORRA-0528_RainGutter_TroughStop**: Closed end. Right-hand end seen from the street; turn it by 180 degrees for a run on the back of the house, use a mirrored instance (scale X = -1) for the left-hand end.
* **ORRA-0529_RainGutter_TroughOutsideCorner**: Outside corner: the gutter comes along +X with the street at -Y and turns to +Y. Mitred joint wrapped and lined with lead. Legs 0.5 m from the axis crossing.
* **ORRA-0529_RainGutter_TroughInsideCorner**: Inside corner: the gutter comes along +X with the street at -Y and turns to -Y. Mitred joint wrapped and lined with lead. Legs 0.5 m from the axis crossing.
* **ORRA-0530_Downspout_SquareLeadShoe**: Square lead pipe, 58 mm, with cast ears every 0.7 m and a hollowed stone at the foot that throws the water into the street. For narrow lanes: sticks out 0.10 m from the wall. Pipe axis and joint height as ORRA-0030.
* **ORRA-0530_Downspout_SquareNeck**: Small box head with a bent square neck. Reaches the outlet of ORRA-0528 on a 38 degree eave with 0.38 m overhang, wall head 3.0 m above the floor line, pipe joint at 1.5 m. On the steep roof ORRA-0521 the gutter lies inside the wall: there the pipe starts at a scupper instead.
* **ORRA-0530_Downspout_SquarePipe3m**: One storey of square lead pipe. Repeats every 3 m along +Z.
* **ORRA-0531_TimberTruss_KingPost5m**: Light king-post truss for a building 5 m deep under a 38 degree roof. Meant for close spacing, one every 1.2 to 1.5 m, so the purlins can stay thin. Its top lies 0.29 m (measured upright) below the roof boarding of ORRA-0021; turned drop under the tie beam as ornament. Clear height under the tie beam = wall head.
* **ORRA-0532_RoofLantern_Hexagon**: Six-sided lantern, 0.92 m across the flats, for stair heads and small rooms: a post at every corner, steep glass roof, 2.0 m high with the spike. Needs a round or six-sided opening of about 0.8 m in a flat roof; all lights are fixed. Glass: opaque dark material with Nanite on; see-through version (Nanite off, 2 automatic LODs) only if the room below is open to the player.
* **ORRA-0533_ChimneyStack_SlimBrick**: Slim brick stack, 0.47 m square, one flue with a louvred clay pot, for the 52 degree ridge ORRA-0521. The lead flashing is shaped for that slope. The part below the ridge line is meant to disappear in the roof. No smoke and no flue inside.
* **ORRA-0534_RoofCowl_RoundNeck**: Slim copper vent for the steep ridge, lead saddle and three iron stays. The bent hood is a separate mesh on the point `hood_axis` and turns with the wind.
* **ORRA-0534_RoofCowl_ElbowHood**: Bent hood made of folded rings with a small vane. Turns freely about Z; the opening looks to -X, the vane to +X, so the wind keeps the opening on the lee side.
* **ORRA-0535_TimberBalcony_NarrowBoarded**: 1.6 x 0.75 m, for lanes and narrow fronts: five double joists only 0.33 m apart run 0.24 m into the wall, no brackets underneath. Closed breast of sawn boards, rail at 1.0 m. Give the door behind it the same floor level.
* **ORRA-0536_StoneCorbelBalcony_BowFront**: Half-oval balcony 1.64 m wide and 0.86 m deep for a single tall window: one slab on a corbel of four stacked stones, iron rail 1.0 m with a frieze of rings. The corbel ends at the wall face; place it on a stone, brick or plaster wall at least 0.30 m thick.
* **ORRA-0537_TimberGallery_NarrowBay2m5**: Light gallery 1.4 m deep for lanes: turned posts only 1.25 m apart, sawn arches between them, flat metal roof, clay floor behind a stone kerb. Repeats every 2.5 m along +X. Free height 2.13 m at the posts and 2.30 m in the middle of each arch. The roof meets the wall at 3.05 m: keep windows of the next storey above 3.25 m.
* **ORRA-0537_TimberGallery_NarrowEnd**: Left end with post, breast and boarded cheek. For the right-hand end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-0538_GalleryScreen_FoldingLeaf**: First leaf of a folding screen for the 1.25 m post spacing of ORRA-0537: put it at x = 0.071 m beside a post, floor level, on the post line. Woven laths let the air through and break the low sun; boards below. Turns about Z. Two leaves close the gap of 1.11 m.
* **ORRA-0538_GalleryScreen_FoldingOuterLeaf**: Second leaf, hinged to the first at its point `next_leaf`; drop bolt and ring. Folds back against the first leaf (0 to 178 degrees about Z).
* **ORRA-0539_TimberStair_Winding**: Winding stair for back yards and narrow lanes, needs only 2.5 x 2.6 m: 18 risers of 0.175, treads of 20 degrees, clear width 0.98 m, going 0.26 m on the walking line. Runs counter-clockwise going up and arrives on a platform 1.3 m wide and deep in front of the door. Every tread has its own collision block. Use a door whose leaf opens inwards: there is no room for a leaf on the platform.
* **ORRA-0540_StoneStair_WallTreads**: Stones 0.95 m long that grow out of the wall, nothing underneath: the lane or a cellar window below stays open. 18 risers of 0.175, going 0.28, platform 1.36 x 1.16 m on two corbels, iron rail. The stones run 0.24 m into the wall: use it only on stone, brick or plaster walls 0.30 m thick, not on timber frames. Needs 5.4 m of wall to the left of the door axis. Use a door whose leaf opens to the right.
* **ORRA-1021_ClayGableRoof_ShedDormer7m**: Bay for a house 7 m wide and 8 m deep, 38 degrees, same eaves and ridge height as ORRA-0021, so the two can stand in one row. A dormer 2.8 m wide with four casements breaks the front slope. The purlins span the full 7 m between the gable walls and are stiffened by iron tie rods; rafters every 0.50 m. Both ends take the gable end ORRA-0021 GableEnd (Batch_008). Underside open and modelled.
* **ORRA-1021_ClayGableRoof_KneeWall7x8**: Wall ring 7 x 8 m, 1.10 m high, with a row of low windows under the eaves, for the row house ORRA-1007: with it the attic can be entered from the stair. Set it on the wall heads at z = 3.0 and the roof 1.10 m higher. Side walls are blind party walls.
* **ORRA-1022_SeamMetalRoof_ClearSpan6m**: Lean-to roof 6 m long and 5 m deep at 8 degrees for workshops and stores, against a wall at y = 5. One trussed beam per 6 m carries four purlins, so the floor below has no posts. Sheets with capped wooden rolls every 0.75 m and one skylight. Repeats every 6 m along +X; ORRA-1022 EndInfill closes the triangle over the side wall. The rods hang down to 0.55 m below the wall head at the middle of the beam: keep the wall at 2.9 m or higher.
* **ORRA-1022_SeamMetalRoof_ClearSpanEnd**: Boarded triangle over a level side wall with verge board, for the left end. For the right end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-1023_ShallowHipRoof_GabletEnd10m**: Half of a hipped roof for a building 10 m deep, 20 degrees, 0.75 m eaves on pairs of shaped brackets 1.67 m apart. A louvred gablet above the hip airs the loft. Two ends, the second turned by 180 degrees at (10, 10, 0), cover a 10 x 10 m building; put ORRA-1023 Mid5m between them for longer ones. Boarded ceiling at wall-head level.
* **ORRA-1023_ShallowHipRoof_GabletMid5m**: Middle bay between two ends of ORRA-1023. Repeats every 5 m along +X.
* **ORRA-1024_SawtoothRoof_WideBay6m**: Large tooth, 6 m along +X and 12 m across, for a shipyard hall: a timber girder with iron rods stands behind the glass and carries the crest from wall to wall, so the hall needs no posts under it; principal rafters every 1.97 m, sheet-metal slope. Repeats every 6 m along +X. The glazing faces -X, away from the fixed sun. The last tooth needs ORRA-1024 EndEave. All lights are fixed. Underside open and modelled.
* **ORRA-1024_SawtoothRoof_WideEndEave**: Wall plate and fascia for the outer low side of the last bay of ORRA-1024; without it a slot stays open under the boards. A gutter fits on the point `gutter`.
* **ORRA-1025_FlatParapetRoof_TerracePergola**: Roof terrace for the row house ORRA-1007 (7 x 8 m), an alternative to its gable roof. Four posts 3.45 x 4.6 m apart carry a pergola; front with four piers and iron rails, solid parapets on the other sides, stone flags falling to two scuppers at the back, masonry bench. The stair opening has a low stone kerb; the guard rail of the house stands inside it. Lies on the board floor of the house: no ceiling of its own.
* **ORRA-1026_CurvedSlateRoof_SegmentBay5m**: Low segmental roof for halls and boat sheds 10 m deep, 2.2 m high: laminated timber arches 2.5 m apart with iron ties, slates on the steeper part and lead sheet with rolls over the flat crown. The iron ties hang 0.13 m above the wall head. Repeats every 5 m along +X; ORRA-1026 GableEnd closes it. Underside open and modelled.
* **ORRA-1026_CurvedSlateRoof_SegmentGable**: Plastered gable 0.30 m thick with a fan window 2.4 m wide (fixed) and bent verge boards. For the other end turn it by 180 degrees and put it at (5 n, 10, 0).
* **ORRA-1027_RidgeCap_VentRidge3m**: Raised ridge that airs the loft of a wide 38 degree roof: two boards a side on bearers 1 m apart, lead roll on top, copper strip against birds in the gap. Repeats every 3 m along +X; close both ends with ORRA-1027 EndCap. Goes over the clay ridge of the bays.
* **ORRA-1027_RidgeCap_VentEndCap**: Boarded end of the ventilating ridge. For the other end turn it by 180 degrees.
* **ORRA-1028_RainGutter_LeadBox3m**: Timber box gutter 0.27 m wide with a moulded front and lead lining, on shaped consoles 1.5 m apart, for wide roofs, halls and quay buildings. The consoles need a wall or fascia behind them down to 0.47 m below the rim. Repeats every 3 m along +X. Same axis as ORRA-0028.
* **ORRA-1028_RainGutter_BoxOutlet**: 0.6 m piece with a round outlet, 0.16 m, and a leaf cage. ORRA-1030 HopperHead hangs on the point `outlet`.
* **ORRA-1028_RainGutter_BoxStop**: Closed end, right-hand end seen from the street. Mirrored instance (scale X = -1) for the left-hand end.
* **ORRA-1029_RainGutter_BoxOutsideCorner**: Outside corner: the gutter comes along +X with the street at -Y and turns to +Y. Mitred box with one console a side. Legs 0.75 m from the axis crossing.
* **ORRA-1029_RainGutter_BoxInsideCorner**: Inside corner: the gutter comes along +X with the street at -Y and turns to -Y. Splash guards where two roof slopes pour in. Mitred box with one console a side. Legs 0.75 m from the axis crossing.
* **ORRA-1030_Downspout_CastBootDrain**: Cast rectangular pipe 0.16 x 0.12 m with a boot, cleaning plate and an iron grate 0.54 m square in a stone frame, for halls and quay buildings. The grate lies 0.08 m above street level: sink the piece by that much where people walk.
* **ORRA-1030_Downspout_HopperHead**: Hopper head 0.48 m wide with a lead neck. Reaches the outlet of ORRA-1028 on a 38 degree eave with 0.38 m overhang, wall head 3.0 m above the floor line, pipe joint at 1.5 m.
* **ORRA-1030_Downspout_CastPipe3m**: One storey of cast pipe in two lengths, a collar every 1.5 m. Repeats every 3 m along +Z.
* **ORRA-1031_TimberTruss_RodTied12m**: Truss for halls 12 m deep under a 26 degree roof: two timber rafters, each stiffened by a cast strut and iron rods, joined by a double iron tie high above the floor. For wide spacing, 4 to 6 m. The tie hangs -0.10 m above the wall head, so the hall stays open to the roof. Purlins sit on the struts and at the ridge.
* **ORRA-1032_RoofLantern_Monitor2x4**: Long lantern 2.4 x 4.4 m for halls: tall lights on all four sides under a low sheet-metal roof with a louvred ridge. Posts 1.1 to 1.4 m apart. Opening in the roof below: 2.2 x 4.2 m. All lights are fixed. Glass: opaque dark material with Nanite on; see-through version (Nanite off, 2 automatic LODs) only if the hall below is open to the player.
* **ORRA-1033_ChimneyStack_PartyWallSix**: Broad stack 0.58 x 2.48 m across the ridge of a 38 degree roof, for the party wall between two houses: six flues with clay pots of three makes, plastered with stone corners and three shallow recesses a side. The lead flashing is shaped for that slope. The part below the roof is meant to disappear in it. No smoke and no flues inside.
* **ORRA-1034_RoofCowl_RidgeVent**: Louvred vent 2.6 m long that sits astride a 38 degree ridge, for barns, granaries and halls: two bays of louvres a side, copper hipped roof. Fixed, no moving parts. The boarded foot is shaped for that slope and disappears in the roof.
* **ORRA-1035_TimberBalcony_Wide5m**: 5.0 x 1.5 m on only three struts 2.3 m apart, so shop windows below stay free. The struts reach 2.13 m under the floor: clear height under them is 1.0 m at the wall and full height from 0.9 m out, with a street 3.15 m below. Rail 1.02 m, crossed panels. Needs a flat wall down to z = -2.15 at the three posts.
* **ORRA-1036_StoneCorbelBalcony_Balustrade**: 4.2 x 1.25 m for a double door on a public building: slabs on four scrolled consoles 1.2 m apart, balustrade of 18 turned balusters between five pedestals, rail 1.02 m. Heavy: place it on a stone wall. Free walking depth 0.98 m.
* **ORRA-1037_TimberGallery_WideBay5m**: Deep gallery for market halls and inns: 3 m deep, a single heavy post on a stone base every 5 m, long curved braces, a cross tie with a purlin, clay tiles, stone floor. Repeats every 5 m along +X (post in the middle of the bay). Free height 2.42 m under the beam. The roof meets the wall at 3.94 m: use it on tall ground floors or keep windows of the next storey above 4.15 m.
* **ORRA-1037_TimberGallery_WideEnd**: Left end with post, low wall with a stone seat 0.51 m high and boarded gable. For the right-hand end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-1038_GalleryScreen_SlidingTrack**: Screen for the 5 m post spacing of ORRA-1037 (4.75 m between the posts): two fixed lattices, a passage of 1.59 m in the middle and an iron rail for the sliding leaf ORRA-1038 SlidingLeaf. Its side posts disappear in the stone bases of the gallery posts, and the braces of the gallery pass through the lattices; the leaf runs in front of the braces. Free height 2.29 m.
* **ORRA-1038_GalleryScreen_SlidingLeaf**: Leaf 1.62 x 2.09 m with upright louvres on two iron rollers. Place it on the point `leaf_closed` of ORRA-1038 and slide it up to 1.56 m along +X or -X.
* **ORRA-1039_TimberStair_DoubleFlight**: Two flights along the wall meet on a platform 2.7 x 1.75 m on two posts 2.5 m apart; the ground-floor door between them stays free, clear height 2.74 m. 18 risers of 0.175, going 0.28, clear width 1.15 m. Needs 6.1 m of wall on each side of the door axis and 2.0 m of street depth.
* **ORRA-1040_StoneStair_BroadLanding**: Broad stair straight out from the building, 3 m wide and 8.3 m long, for halls and squares: twice nine risers of 0.175, going 0.32, half landing 1.45 m deep, solid side walls with piers, the three lowest steps wider than the rest. Arched recesses 0.85 m deep under the platform on both sides are real openings. For a double door. The back towards the house is open: it needs the wall behind it.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_TernePlate | 2.0 | 2048 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 56 passed clean, 11 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0521_ClayGableRoof_SteepBay: seam_x: all 94 open seam vertices lie within 1 mm of the opposite edge; 3 of 833 capped seam vertices are more than 1 mm from the opposite edge (worst 100.6 mm): ends are closed, so a visible step, not a hole
* ORRA-0524_SawtoothRoof_NarrowEndEave: pivot: origin is 2.384 m outside the bounds
* ORRA-0530_Downspout_SquarePipe3m: seam_z: 4 of 36 capped seam vertices are more than 1 mm from the opposite edge (worst 6.5 mm): ends are closed, so a visible step, not a hole
* ORRA-0531_TimberTruss_KingPost5m: pivot: origin is 0.047 m outside the bounds
* ORRA-0532_RoofLantern_Hexagon: pivot: origin is 0.011 m outside the bounds
* ORRA-0538_GalleryScreen_FoldingLeaf: pivot: origin is 0.035 m outside the bounds
* ORRA-0538_GalleryScreen_FoldingOuterLeaf: pivot: origin is 0.035 m outside the bounds
* ORRA-1024_SawtoothRoof_WideEndEave: pivot: origin is 5.883 m outside the bounds
* ORRA-1031_TimberTruss_RodTied12m: pivot: origin is 0.097 m outside the bounds
* ORRA-1032_RoofLantern_Monitor2x4: pivot: origin is 0.012 m outside the bounds
* ORRA-1038_GalleryScreen_SlidingLeaf: pivot: origin is 0.075 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The white figure is 1.75 m tall, the cube 1 m. Fixed parts are shown with their
moving parts in place. The `_assembly_*.png` pictures join the finished meshes by their connection points; plain walls in them are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews` rebuilds everything in this folder, `python scenes.py` the assembly pictures (needs Batch_008 and Batch_019 with their .blend files).

## Tests
* **Walking:** the four stairs (0539, 0540, 1039, 1040) were checked with the walk checker of Tool Q against the finished files, once on the collision hulls and once on the visible mesh: 4 of 4 connect the street at
  -0.15 m with the floor at 3.0 m. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 67 of 67 pieces facing outward. Seven had single parts turned inside out and were corrected before delivery.
* **Files:** every FBX was imported again into an empty Blender scene. Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **Stairs and cantilevers are designed by eye and rule of thumb.** Riser, going and headroom were checked, strength was not calculated.
* **0539:** the winding stair is tight. The treads are 0.98 m wide, but only 0.12 m deep next to the post. In the grid test the body passes; the real character may still brush the post.
* **0525:** the hood covers the stair of ORRA-0507 only in the place where that house has it.
* **1037:** the roof meets the wall at 3.94 m. Under a house with a 3.0 m storey it covers the sills of the next floor.
* **Lead** looks brownish in the low amber sun and can be taken for stone from a distance, most of all on the pipes 0530.
* **0541 onwards** (doors and windows, narrow and wide) are not made yet; the openings here take the windows of Batch_008.
* Long rows of the same roof bay repeat the same tiles. Break them up with chimneys, vents and lanterns.
* The leaves have simple box collision. A leaf that moves in the game needs its own movable actor.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0536_StoneCorbelBalcony_BowFront`: open undersides and ends closed. `0523_ShallowHipRoof_Pavilion4x4` and `1023_ShallowHipRoof_GabletEnd10m`: the feet of the metal hip rolls are closed. The wall plates of `0523` came through the slates beside the hips and now lie below them. On `1023` the ridge roll is closed at the small gable, and the soffit boards at the eave corners no longer lie in one plane. `0521_ClayGableRoof_SteepBay`: a tile bent at the joint of two bays lies flat again. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0535_TimberBalcony_NarrowBoarded`, `0537_TimberGallery_NarrowBay2m5`, `0537_TimberGallery_NarrowEnd`, `1025_FlatParapetRoof_TerracePergola`, `1035_TimberBalcony_Wide5m` and `1038_GalleryScreen_SlidingLeaf`: on brackets, arch boards, pergola beams and slats, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `1040_StoneStair_BroadLanding`: the open slit of 2.5 cm under the landing is closed, and mortar inside the steps keeps light from coming through the joints. The side towards the house is still open, as it stands against a wall. `1035_TimberBalcony_Wide5m`: the bosses on the crossed braces are closed at the back. Origin, size, connection points, collision and material names are unchanged.
* `0524_SawtoothRoof_NarrowBay2m5`: a batten lies under the lead of the ridge and the ends of the lead are closed; before, one saw between the tiles and the lead. The piece is 4 mm higher; origin, connection points, collision and material names are unchanged.
* `0539_TimberStair_Winding` and `1039_TimberStair_DoubleFlight`: the pointed caps of the newel posts now have four sides like the posts; before, they had five. Origin, size, connection points, collision and material names are unchanged.
* `1035_TimberBalcony_Wide5m` is 17 mm narrower and 5 mm less deep because its square caps now have four corners; origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the lead strips of `0522_SeamMetalRoof_BracketCanopy`, `0537_TimberGallery_NarrowBay2m5`, `0537_TimberGallery_NarrowEnd`, `1037_TimberGallery_WideBay5m` and `1037_TimberGallery_WideEnd` (11 to 24 mm), the latch of `0538_GalleryScreen_FoldingOuterLeaf` and plate and bolts of `1031_TimberTruss_RodTied12m` (12 mm). The outer posts of `0539_TimberStair_Winding` have a wider cap that sits on the post. The iron balls of `0522` sit on the bracket bar and its scroll lies on that bar and reaches the top bar (the balls hung up to 50 mm and the scrolls 126 mm away from it). In both `0537` parts the ties reach the wall (81 mm short before) and an upper plate carries the rafters (about 8 cm above the beam before). The arms of the two brackets of `0522_SeamMetalRoof_BracketCanopy` reach the front edge of the roof (they ended 16 cm behind it). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0538_GalleryScreen_FoldingOuterLeaf` 5 mm less deep, `1037_TimberGallery_WideEnd` 4 mm higher.
