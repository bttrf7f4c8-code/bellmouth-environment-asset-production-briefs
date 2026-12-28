# Batch_026 - Lighting and street furniture: lane and square versions

Catalog rows **ORRA-0761 to ORRA-0780** (variant V2, compact lane or doorway arrangement) and **ORRA-1261 to ORRA-1280** (variant V3, large public square arrangement): 40 assets and
2 companion pieces. They are the small and the large sister of the street set `ORRA-0261` to `0280` (Batch_009).

None is a scaled copy. In the lane version nearly everything hangs on a wall or folds away, so the lane stays free; in the square version the pieces stand alone and are used from all sides.
The set follows the project owner's concept pictures: street lanterns with scroll brackets, green cast iron, the clay pot with a shrub beside the stairs, yellow-striped cloth, vines over
the street, copper roofs, and the tower with a clock and a bell between two curved green horns, which comes back here as a clock pillar.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the ground, z = 0. Pieces for a wall have their back at y = 0 and look to -Y (Unreal: +Y).
* **Hanging on a wall** (no ground contact): the pivot is on the wall face. Fixing heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0763` porch lantern | 2.6 m |
| `0775` notice case | 1.5 m |
| `0776` corner boards | 2.6 m |
| `0777` washing line | 3.4 m or more, from wall to opposite wall, 3.2 m |
| `0779` drying rack | 1.9 m |
| `0780` wall clock | 2.9 m |
| `1266` wall light | 3.0 m |

* **Inner corner** (two walls, x = 0 and y = 0; room to +X and -Y): `0766`, `0769`. **Outer corner** of a house: `0776`.
* **Under a ceiling:** `0764`, `1264`, and `0767` under a window head.

## Pieces that go together
* **Clock pillar 1280:** put `HornClock_Bell` on the `bell_axle` point. It swings round local X.
* **Lantern line 1263:** masts 8.17 m apart, centre to centre; the line starts on `line 1` of the first mast (+X side) and ends on `line 3` of the second (-X side). House walls 8 m apart work too.
* **Seat steps 1269:** place the first piece, then each next one on `end`, turned by -30 degrees. Twelve pieces close the ring of 5 m inner radius, six make a half circle.

## Light
Flames are emissive (`M_BM_LampGlow`), and every lamp has one or more `light` points in the manifest (`snap.connections`) for a warm point light. Do not give every flame its own light:
for `1264`, `1267` and `1263` one to three lights are enough. Flames do not flicker by themselves.

## Sizes
| Row | Lane (V2) | Square (V3) |
|---|---|---|
| 61 Street lamp | shepherd's crook, 2.65 m | column with five lanterns, 5.5 m |
| 62 Low light | lit niche beside a doorstep | round stone seat with light below |
| 63 Hanging lantern | on pulleys at a wall arm | line of seven over 8 m, with mast |
| 64 Glass lamp | one fluted bell glass | iron ring with nine globes, 2 m |
| 65 Oil lamp | night lamp with finger loop | storm lamp on a tripod, 1.96 m |
| 66 Wall light | copper leaves in a room corner | shield with three oil bowls, 0.9 m |
| 67 Candles | jar on a wire hanger | copper tray with eleven glasses |
| 68 Bench | folds down from the wall | back to back, iron frames, 3.2 m |
| 69 Curved bench | quarter round in a corner | three tiers of a ring |
| 70 Covered bench | wall seat with a shake hood | vine arbour with a long bench |
| 71 Table | round stone top, two stools | 5 m table with four benches |
| 72 Cups | wall tap with cup hooks | pillar with four spouts, eight cups |
| 73 Planter | folded copper trough | eight-sided bed with tree and seats |
| 74 Pot | clay pot with shrub | man-high glazed jar with tree |
| 75 Notices | glazed wall case | round kiosk with copper dome |
| 76 Signs | two boards on a house corner | post with eight boards and a lantern |
| 77 Washing line | pulleys across the lane | three frames, four ropes, 9 m |
| 78 Shade | cloth over one door | market tent, 7.2 x 7.2 m |
| 79 Drying rack | five arms fan out from the wall | roofed stand with six trays |
| 80 Clock and bell | wall clock with a bell | pillar with four dials and horned bell, 7 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0761_LaneCrook_HookLamp | primary | 0.35 x 0.81 x 2.65 | one-off | 4,736 | 2 | foot of the stone on the ground; the lantern hangs towards -Y |
| ORRA-0762_DoorstepLight_StoneNiche | primary | 0.4 x 0.33 x 0.51 | one-off | 2,468 | 1 | on the ground at the wall face, middle; the niche looks to -Y |
| ORRA-0763_PorchLantern_PulleyBracket | primary | 0.19 x 0.55 x 1.1 | one-off | 5,084 | 1 | on the wall face (y = 0), street side to -Y, in the middle of the wall plate; fix it at 2.6 m |
| ORRA-0764_PassagePendant_BellGlass | primary | 0.33 x 0.33 x 0.51 | one-off | 4,108 | 1 | on the ceiling; the lamp hangs down |
| ORRA-0765_NightLamp_FingerLoop | primary | 0.16 x 0.12 x 0.18 | one-off | 6,464 | 1 | centre of the base |
| ORRA-0766_CornerSconce_CopperLeaves | primary | 0.16 x 0.16 x 0.47 | one-off | 2,020 | 1 | in the inner corner of two walls (x = 0 and y = 0), room towards +X and -Y; fix it at 1.6 to 1.8 m |
| ORRA-0767_WindowJar_WireHanger | primary | 0.1 x 0.1 x 0.41 | one-off | 4,092 | 1 | hook on the head of the window or door frame; the jar hangs down |
| ORRA-0768_WallBench_FoldDown | primary | 1.12 x 0.39 x 0.84 | one-off | 3,348 | 2 | on the ground at the wall face, middle |
| ORRA-0769_CornerSeat_QuarterStone | primary | 0.76 x 0.8 x 0.5 | one-off | 3,506 | 4 | in the inner corner of two walls (x = 0 and y = 0), at ground level; the seat opens to +X and -Y |
| ORRA-0770_WallSeat_ShakeHood | primary | 1.58 x 1.1 x 2.57 | one-off | 8,124 | 4 | on the ground at the wall face, middle |
| ORRA-0771_LaneTable_TwoStools | primary | 1.53 x 0.87 x 0.74 | one-off | 5,452 | 5 | centre of the table foot on the ground |
| ORRA-0772_CupShelf_WallTap | primary | 0.43 x 0.22 x 1.5 | one-off | 5,062 | 3 | on the ground at the wall face, middle |
| ORRA-0773_DoorstepTrough_FoldedCopper | primary | 0.86 x 0.41 x 0.6 | one-off | 9,080 | 1 | centre on the ground |
| ORRA-0774_ClayPot_DoorShrub | primary | 0.89 x 0.84 x 1.29 | one-off | 17,250 | 2 | centre on the ground |
| ORRA-0775_NoticeCase_WallGlass | primary | 0.73 x 0.15 x 0.89 | one-off | 3,364 | 1 | on the wall face (y = 0), street side to -Y, centre of the case; fix it at 1.5 m |
| ORRA-0776_CornerFingers_TwoBoards | primary | 0.75 x 0.75 x 0.53 | one-off | 2,490 | 3 | on the outer corner of a house (walls y = 0 towards -X and x = 0 towards +Y); fix it at 2.6 m |
| ORRA-0777_LaneLine_WallPulleys | primary | 3.2 x 0.06 x 1.11 | 3.2 x 0 x 0 | 13,360 | 0 | on the first wall, middle of its bracket; the line runs along +X to the opposite wall at 3.2 m; fix it at 3.4 m or higher |
| ORRA-0778_DoorShade_StripedCloth | primary | 2.88 x 2.05 x 2.7 | one-off | 4,684 | 2 | on the ground at the wall face, middle of the door |
| ORRA-0779_SwingRods_WallRack | primary | 1.31 x 0.74 x 0.67 | one-off | 22,716 | 1 | on the wall face (y = 0), street side to -Y, middle of the board; fix it at 1.9 m |
| ORRA-0780_BellClock_WallCase | primary | 0.52 x 0.26 x 1.25 | one-off | 13,452 | 2 | on the wall face (y = 0), street side to -Y, centre of the dial; fix it at 2.9 m |
| ORRA-1261_SquareLamp_FiveLanterns | primary | 1.79 x 1.79 x 5.74 | one-off | 18,340 | 5 | centre on the ground |
| ORRA-1262_DrumLight_StoneSeat | primary | 1.2 x 1.2 x 0.61 | one-off | 4,952 | 1 | centre on the ground |
| ORRA-1263_LanternLine_SevenLights | primary | 8.03 x 0.25 x 0.94 | 8 x 0 x 0 | 17,484 | 0 | fixing point of the wire at the start; the line runs along +X, 8 m long |
| ORRA-1263_LanternLine_Mast | companion | 0.54 x 0.54 x 4.89 | one-off | 2,808 | 2 | centre on the ground |
| ORRA-1264_GlobeRing_NineLights | primary | 1.9 x 1.93 x 1.33 | one-off | 45,084 | 1 | on the ceiling; the lamp hangs down |
| ORRA-1265_StormLamp_Tripod | primary | 0.91 x 0.79 x 1.98 | one-off | 13,528 | 2 | centre on the ground |
| ORRA-1266_FacadeLight_ThreeBowls | primary | 0.91 x 0.38 x 1.07 | one-off | 7,900 | 2 | on the wall face (y = 0), centre of the shield; street side to -Y; fix it at 3.0 m |
| ORRA-1267_SillTray_ElevenGlasses | primary | 1.36 x 0.18 x 0.17 | one-off | 6,996 | 1 | centre on the sill; the room side is +Y |
| ORRA-1268_DoubleBench_IronFrames | primary | 3.2 x 1.29 x 1.01 | one-off | 21,732 | 5 | centre on the ground |
| ORRA-1269_SeatTiers_ArcOf30 | primary | 3.35 x 2.38 x 1.28 | one-off | 11,600 | 12 | front edge at the start of the arc, on the ground; the seats look to the ring centre (0, -5, 0) |
| ORRA-1270_VineArbour_LongBench | primary | 6.33 x 4.65 x 3.13 | one-off | 72,808 | 9 | centre on the ground, open front to -Y |
| ORRA-1271_LongTable_FourBenches | primary | 5 x 1.98 x 0.96 | one-off | 18,196 | 6 | centre on the ground |
| ORRA-1272_CupFountain_FourSides | primary | 2.04 x 2.04 x 2.81 | one-off | 34,156 | 7 | centre on the ground |
| ORRA-1273_TreePlanter_SeatRim | primary | 2.79 x 2.79 x 3.2 | one-off | 51,475 | 2 | centre on the ground |
| ORRA-1274_GiantJar_SmallTree | primary | 1.4 x 1.33 x 3.73 | one-off | 49,013 | 3 | centre on the ground |
| ORRA-1275_NoticeDrum_CopperDome | primary | 1.72 x 1.72 x 3.7 | one-off | 12,562 | 3 | centre on the ground |
| ORRA-1276_SquareSignpost_EightBoards | primary | 1.94 x 1.67 x 4.79 | one-off | 17,032 | 4 | centre on the ground |
| ORRA-1277_SheetLines_ThreeFrames | primary | 11.29 x 2.44 x 2.97 | one-off | 64,572 | 8 | first frame at ground level; the lines run along +X, 9 m |
| ORRA-1278_MarketTent_MiddleMast | primary | 9.96 x 9.96 x 5.1 | one-off | 24,584 | 10 | foot of the middle mast on the ground |
| ORRA-1279_DryingStand_SixTrays | primary | 4.34 x 3.05 x 3.05 | one-off | 77,736 | 9 | centre on the ground, work side to -Y |
| ORRA-1280_HornClock_FourDials | primary | 3.1 x 3.1 x 7.26 | one-off | 32,108 | 8 | centre on the ground, first dial to -Y |
| ORRA-1280_HornClock_Bell | companion | 0.67 x 0.61 x 0.74 | one-off | 7,992 | 1 | axle of the bell; it swings round local X |

### Notes per asset

* **ORRA-0761_LaneCrook_HookLamp**: Lane lamp like a shepherd's crook, 2.65 m high, on a stone of 0.34 x 0.30 m, for lanes too narrow for the street lamp ORRA-0261. The lantern hangs 0.5 m in front, its underside at 1.78 m, so stand it close to a wall or a planter, not in the walking line.
* **ORRA-0762_DoorstepLight_StoneNiche**: Low stone light beside a doorstep, 0.40 x 0.33 m, 0.51 m high: a small oil lamp behind glass and iron bars with a copper reflector, lights the step and not the eyes. Back stands against the wall. Compact counterpart of the free-standing bollard ORRA-0262.
* **ORRA-0763_PorchLantern_PulleyBracket**: Six-sided porch lantern that is let down for lighting: cord over two brass pulleys to a cleat 1 m below. Reaches 0.55 m from the wall, underside of the lantern 0.47 m below the pivot.
* **ORRA-0764_PassagePendant_BellGlass**: Short ceiling lamp for passages, stairs and doorways: brass rose, rigid tube, fluted bell-shaped glass, 0.33 m wide and 0.51 m high in all. Hang it at 2.6 m or higher. The glass needs the translucent material.
* **ORRA-0765_NightLamp_FingerLoop**: Small night lamp for a shelf, a sill or a bedside, 0.18 m high, carried by a finger loop. Holds oil for one night. Smaller and lower than the table lantern ORRA-0265.
* **ORRA-0766_CornerSconce_CopperLeaves**: Candle in the corner of two walls: a hammered copper leaf on each wall throws the light into the room. 0.46 m high, 0.15 m along each wall. Needs an inner corner; the flat sconce is ORRA-0266.
* **ORRA-0767_WindowJar_WireHanger**: Candle in a glass jar on a wire, 0.40 m from hook to underside, for a small window or a doorway. Sand in the bottom holds the candle. The glass needs the translucent material.
* **ORRA-0768_WallBench_FoldDown**: Folding bench for two on a house wall, 1.12 m wide, seat 0.45 m high, 0.38 m deep. Shown folded down on two iron struts. For lanes and doorways where a standing bench would block the way.
* **ORRA-0769_CornerSeat_QuarterStone**: Quarter-round stone seat for the inner corner of a lane or a courtyard, 0.77 m along each wall, 0.465 m high. Seats one or two. The open arc bench is ORRA-0269.
* **ORRA-0770_WallSeat_ShakeHood**: Waiting seat for two with a shake hood and one wind board, fixed to a house wall, 1.36 m wide, 0.5 m deep at the ground, headroom 2.06 m under the arms. For ferry and tram stops in narrow lanes; the free-standing shelter is ORRA-0270.
* **ORRA-0771_LaneTable_TwoStools**: Round stone-topped table, 0.70 m across and 0.74 m high, on a green cast foot, with two timber stools. Fits a lane, a balcony or the front of a tea house. Table and stools are one mesh.
* **ORRA-0772_CupShelf_WallTap**: Drinking tap on a house wall: copper pipe, brass tap at 1.12 m, small half-round stone bowl at 0.88 m with a drain, three enamel cups on hooks above. 0.42 m wide, 0.22 m deep. No water jet; the tap is closed.
* **ORRA-0773_DoorstepTrough_FoldedCopper**: Narrow planter of folded copper for a doorstep or a wide sill, 0.82 x 0.21 m, 0.29 m high without plants. Low bushes, grasses, flower spikes and ivy over the rim. The plants are part of the mesh.
* **ORRA-0774_ClayPot_DoorShrub**: Clay pot, 0.48 m across and 0.41 m high, with a dense evergreen shrub, 1.25 m in all, after the pot beside the stairs in the street picture. For door sides and stair feet; the tall glazed jar is ORRA-0274.
* **ORRA-0775_NoticeCase_WallGlass**: Glazed notice case for a house wall, 0.64 x 0.84 m, 0.1 m deep, green frame, copper lid. Four sheets with pen strokes, no readable text: swap the paper texture for real notices. The glass needs the translucent material; the free-standing board is ORRA-0275.
* **ORRA-0776_CornerFingers_TwoBoards**: Two pointing boards on the corner of a house, 0.62 x 0.17 m each: one shows water, one bread, with bars instead of words. Each points away from the corner along its wall. Takes no room in the lane; the post with four boards is ORRA-0276.
* **ORRA-0777_LaneLine_WallPulleys**: Washing line across a lane: an endless rope over two wooden pulleys, 3.2 m from wall to wall, four cloths and pegs. The wash hangs 1 m below the pivot. For other widths scale only the middle or move the second bracket. Cloth does not move and has no collision.
* **ORRA-0778_DoorShade_StripedCloth**: Cloth shade over one door, 1.8 m wide and 1.45 m deep: yellow and white stripes, tied to two wall rings and two thin poles. 2.62 m high at the wall, 1.97 m under the hem in front. Guy ropes reach 0.55 m further out; the cloth does not move. The square sail is ORRA-0278.
* **ORRA-0779_SwingRods_WallRack**: Drying rack for a house wall: five wooden arms, 0.66 m long, fan out from one pin; three carry herbs, one a cloth. Shown opened; in use the arms fold flat to the wall. Hangs under an eave or beside a kitchen door. The standing pole frame is ORRA-0279.
* **ORRA-0780_BellClock_WallCase**: Small wall clock with a shift bell under it, for a lane corner or a workshop door: dial 0.42 m across with twelve strokes and no figures, green case, copper hood, pull chain down to 1 m below. The clock on the tower in the harbour picture is the model. The hands are fixed; bell and chain do not move.
* **ORRA-1261_SquareLamp_FiveLanterns**: Centre lamp for a square: green cast column on an eight-sided stone foot with two steps, four hanging lanterns on scroll arms and one on top, 5.5 m high, arms 1.4 m across. The lanterns hang with the underside at 3.4 m. The steps (0.17 m each) serve as a seat. Five warm lights at `light 1` to `light 5`.
* **ORRA-1262_DrumLight_StoneSeat**: Round stone seat with light underneath, 1.2 m across, 0.47 m high: glass band behind green iron bars shines on the paving. For squares and quays where a lamp post would block the view; several in a row lead along a path. Emissive flames plus one point light at `light`. The glass needs the translucent material.
* **ORRA-1263_LanternLine_SevenLights**: Lantern line for festivals and market squares: 8 m of wire with 0.42 m sag, three six-sided lanterns and four glass globes. Lowest point 0.95 m under the fixing point. Hang it between two Masts, house walls or trees at 4.2 m. No collision. The wire does not swing.
* **ORRA-1263_LanternLine_Mast**: Slender green iron mast for lantern lines, 4.6 m high, with four rings at 4.2 m, one to each side. Set masts 8.17 m apart (centre to centre) for one line.
* **ORRA-1264_GlobeRing_NineLights**: Ring lamp for halls, arcades and covered markets: iron hoop on three chains with nine glass globes, 1.96 m across, 1.33 m from ceiling to underside. Hang the underside at 2.8 m or higher. One warm light in the middle is usually enough; the nine light points are in the manifest.
* **ORRA-1265_StormLamp_Tripod**: Big storm lamp with brass tank and copper hood on a folding tripod, 1.96 m high: work light for night markets, landings and repairs on a square. Lamp and tripod are one mesh. The glass needs the translucent material.
* **ORRA-1266_FacadeLight_ThreeBowls**: Large wall light for public buildings: hammered copper shield with a wavy rim, 0.9 m across, and three oil bowls on a scroll arm in front, 0.38 m deep, 1.08 m high in all. Set in pairs beside gates. The shield is plain on purpose; it carries no emblem.
* **ORRA-1267_SillTray_ElevenGlasses**: Copper tray with eleven candle glasses of different size for the wide sill of a public building, 1.36 x 0.17 m, 0.17 m high. An everyday window light without any fixed number or order of candles. Three light points are enough. The glass needs the translucent material.
* **ORRA-1268_DoubleBench_IronFrames**: Double bench for a square, back to back, 3.2 m long and 1.29 m deep, seat 0.44 m high: green iron frames with scrolls, oak slats. Seats ten. For one side against a wall take ORRA-0268.
* **ORRA-1269_SeatTiers_ArcOf30**: Curved stone seating in three tiers for a public square, 30 degrees of a ring of 5 m inner radius, 2.6 m along the front edge, 1.28 m high. Twelve pieces close the ring, six make a half circle for speakers and music. Next piece at `end`, turned by -30 degrees. Seats are 0.42 to 0.44 m high: they are seats, not stairs.
* **ORRA-1270_VineArbour_LongBench**: Vine arbour with a long bench for a public square, 5.4 x 2.0 m, headroom 2.55 m: six stone posts, oak beams, two old vines with grapes, bench for eight with a back rail. Shade and a waiting place in one, after the vines over the street in the concept picture. Leaves use the shared leaf atlas with wind.
* **ORRA-1271_LongTable_FourBenches**: Long table for shared meals on a square, 5.0 x 0.92 m, 0.76 m high, with four loose benches: seats sixteen. Jug, fruit bowl and three cups are part of the mesh. Benches and table are one mesh; they stand on level paving.
* **ORRA-1272_CupFountain_FourSides**: Drinking fountain for a square, usable from four sides: stone pillar with a copper cap, four brass spouts over small bowls, eight cups on chains, 2.7 m high on an eight-sided step of 2 m. Water jets and surfaces are their own slot. Smaller stands: ORRA-0272 and 0772; for washing use ORRA-1241.
* **ORRA-1273_TreePlanter_SeatRim**: Eight-sided stone planter for the middle of a square, 3 m across, rim 0.62 m high, with a small three-stemmed tree, low plants and flowers, and oak seats on four of its sides (0.68 m high, to lean or perch). About 3 m high in all. Plants use the shared leaf atlas with wind.
* **ORRA-1274_GiantJar_SmallTree**: Man-high glazed jar with four handles on a two-stepped stone foot, planted with a small narrow-leaved tree: jar 1.4 m high and 1.0 m across, 3.6 m in all. For the corners of a square or both sides of public steps.
* **ORRA-1275_NoticeDrum_CopperDome**: Round notice kiosk for a square, 1.35 m across, 3.5 m high: eight poster fields on a drum, green joinery, ribbed copper dome, stone step. Thirty-one sheets with pen strokes and no readable text; replace the paper texture for real notices. The two-post board is ORRA-0275.
* **ORRA-1276_SquareSignpost_EightBoards**: Signpost for the crossing of large streets: green cast column on a stone foot, eight pointing boards in two rings, lantern on top, 4.6 m high, boards from 2.5 m up. Each board shows a raised picture and bars on both sides, no words and no place names. Swap the picture plates once the map has its places.
* **ORRA-1277_SheetLines_ThreeFrames**: Communal drying yard: three oak frames 4.5 m apart, four ropes, fifteen sheets and cloths, 9 m long (10.9 m with the braces), 2.4 m wide, line height 2.26 m. Belongs beside the public wash house or fountain (ORRA-1241). Cloth does not move and has no collision, so people walk through.
* **ORRA-1278_MarketTent_MiddleMast**: Large market tent of striped cloth over a middle mast, 7.2 x 7.2 m, 4.8 m high, 2.25 m clear under the hanging edge, eight side poles. Room for eight stalls. Guy ropes reach 1.4 m beyond the poles; keep those strips clear. Cloth and ropes have no collision and do not move.
* **ORRA-1279_DryingStand_SixTrays**: Roofed drying stand for a shared kitchen or a market, 3.6 x 1.5 m, 2.9 m high: six slatted trays with fruit slices, berries and leaves, twelve herb bundles under the ridge, open to the wind on all sides. One tray is pulled out. For fish nets and fish use the harbour racks.
* **ORRA-1280_HornClock_FourDials**: Clock pillar for the main square, 7.6 m high: a small sister of the bell tower in the harbour picture. Stone pillar on two eight-sided steps, a dial of 0.84 m on each of the four sides (twelve strokes, no figures), and a bell between two curved green copper horns. The bell is a separate mesh on `bell_axle`. The hands are fixed at the same time on all sides.
* **ORRA-1280_HornClock_Bell**: Bronze-coloured bell of the clock pillar, 0.61 m wide, with timber yoke, iron straps and clapper. Turns round local X, up to 30 degrees to each side without touching the horns.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AwningStriped | 1.0 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 30 passed clean, 12 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0763_PorchLantern_PulleyBracket: texel_density: M_BM_RopeFibre: 3.86x the density its 0.125 m tile implies
* ORRA-0766_CornerSconce_CopperLeaves: texel_density: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies
* ORRA-0768_WallBench_FoldDown: pivot: origin is 0.100 m outside the bounds
* ORRA-0777_LaneLine_WallPulleys: texel_density: M_BM_RopeFibre: 3.7x the density its 0.125 m tile implies
* ORRA-0778_DoorShade_StripedCloth: texel_density: M_BM_RopeFibre: 3.26x the density its 0.125 m tile implies
* ORRA-0779_SwingRods_WallRack: texel_density: M_BM_RopeFibre: 5.55x the density its 0.125 m tile implies
* ORRA-1270_VineArbour_LongBench: uv_area: 810 of 72808 triangles (1.11%) have no UV area
* ORRA-1274_GiantJar_SmallTree: normals: 0 zero-length/non-finite, 4.60% of corners oppose their face
* ORRA-1275_NoticeDrum_CopperDome: texel_density: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies
* ORRA-1277_SheetLines_ThreeFrames: texel_density: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies
* ORRA-1278_MarketTent_MiddleMast: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies
* ORRA-1279_DryingStand_SixTrays: uv_area: 1000 of 77736 triangles (1.29%) have no UV area
* ORRA-1279_DryingStand_SixTrays: texel_density: M_BM_RopeFibre: 5.54x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** (`1272`): spouts and bowls are their own slots, without texture. Use the water material of the project.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.
* **Paper** on the notice boards has pen strokes only. Replace the texture for real notices.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes;
the paving and the plain walls are stand-ins and not part of the delivery. Two of them are evening pictures with a dimmed sun, to show the lamps.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 42 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walking test** with a body of 0.36 m radius and 1.92 m height: the vine arbour `1270` and the market tent `1278` can be walked through from all open sides, with the collision hulls and with the visible mesh.

## Decisions for the project
* **Clock faces** have twelve strokes and no figures, and all clocks show the same fixed time. The planet always shows the same side to its sun, so how people there divide the day is a story
  decision. If it is not twelve, change `dial()` in `civ_base.py`.
* **The clock pillar** repeats the horned bell of the harbour picture on purpose. If that tower is meant to be the only one of its kind, leave `1280` out.
* **Signs** show pictures (water, leaf, house, fish, bell, bread) and bars instead of words. No place names were invented.
* **The large wall light** and all other pieces carry no emblem.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Bell, clock hands, folding bench, drying arms and cloth do not move. Only the bell of `1280` is a separate mesh.
* **Contents are part of the mesh:** cups, jug, fruit, washing, herbs and plants cannot be taken away one by one.
* **Cloth and ropes have no collision.** People walk through washing and tent edges; keep the guy ropes of `0778` and `1278` out of the walking line.
* **Tent** `1278` is made for level ground.
* **Triangle counts** are in the table below. The largest pieces are the drying stand, the vine arbour and the washing lines.
* Thin parts (chains, wires, ropes, lantern bars) may shimmer in the distance.
