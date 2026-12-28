# Batch_048 - Roads, stairs and bridges: wet coast, hillside and mended versions

60 catalog rows, each with its own construction, and 23 companion pieces (83 meshes):

* **ORRA-1601 to 1620**, V4 "wet coastal drainage": every piece does something with water. Falls, gutters, slotted stones, open gratings, weep holes, a sea wall that throws waves back.
* **ORRA-2101 to 2120**, V5 "sloped / hillside": the climb is built in. Bends that rise, tables that lie level in a steep street, stepped channels, bridges between banks of different height.
* **ORRA-2601 to 2620**, V6 "worn and repaired": every repair has a cause that can be seen. A trench, lost rails, a broken step, a washed-out wall, an arch that fell in.

**13 rows were already filled** by the measured street pieces of Batch_006 (1607, 1609, 1610, 1611, 2101, 2102, 2103, 2115) and Batch_011 (1602, 2107, 2109, 2110, 2111). Here they get a second, different
construction. These 13 meshes carry `role: "alternate"` in the manifest, so the rows are not counted twice; the other 47 are `primary`.

V1 of the same twenty subjects is in Batch_001 and Batch_006, V2 and V3 in Batch_011 and Batch_027.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Heights and directions

* **z = 0 is the walking surface**, or the road at a kerb. Pavement level is z = 0.12, kerb profile as in `ORRA-0107` (0.16 x 0.12 m, back edge on y = 0, road on -Y).
* **+X is the direction of the run**, fronts face -Y (Unreal: +Y). `start` and `end` in the manifest (`snap.connections`) say where the next piece goes.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* **Pieces with a climb must not be pitched.** Their joints are upright, the next piece starts at the `end` point, which lies higher. Their `module_m` has the climb as the third number.
* Mirroring with scale Y = -1 gives the other hand where the notes say so.
* **Lips made on purpose:** 2102 (16 mm between the lapped courses), 2110 (the edge of every pool), 2615 (up to 20 mm, single boards), 2609 (10 mm at the road, 14 mm at the pavement). At all other joints of walked
  surfaces the two sides differ by less than 1 cm in the middle value; single cobbles by up to 2 cm. The middle row of 1602 lies up to 18 mm lower than ORRA-0102 where the two meet.

## Joints to the older batches

| Piece | Goes on with |
|---|---|
| 1601, 1603, 2603, both ends of 2103, `SlopeRoad` ends | ORRA-0101, ORRA-2101_PitchRoad (Batch_006), all 4 m wide |
| 2601, 2602 | replace one tile of ORRA-0101_CobbleRoad_Calm and ORRA-0102, same stones on all edges |
| 1602 | ORRA-0102 |
| 2604, `1604 ..._End` | ORRA-0104 |
| 1605, 2105, 2605 | ORRA-0105 |
| 1608, 2107, 2109, 2607, 2608, low end of `2108 ..._RunOut` | ORRA-0107 |
| 1607, 1609 | ORRA-1610_KerbDrain (Batch_006) |
| 2610, 2611 | ORRA-0110 |
| 2606; 2620; 2616; 2619 | same size and levels as ORRA-0106; 0120; 0116; 0119 |
| 2613 | ORRA-0113 |
| 1615, 2115, 2615 | ORRA-0115 and ORRA-2115_Boardwalk (Batch_006), deck 2 m wide |
| 2618 | bays of ORRA-0118 |

**No direct joint to the measured streets of Batch_011.** `RiseStreet` is 4.88 m wide with pavements 65 mm high, `QuayStreet` falls to one side; the pieces here are made for the 4 m road with a kerb of 0.12 m.
Let one set end before the other begins, for example at a side street. No joint to Batch_011 was measured.

## The climbing road set

8 cm per metre. In this order, each on the `end` point of the one before:

| Piece | Turn at its end | Climb |
|---|---|---|
| `SlopeRoad_Foot2m` | 0 | 0.08 m |
| `BendRoad_R6_Left` / `_Right` | +30 / -30 degrees | 0.2513 m |
| `ORRA-2101_PitchRoad_1m_*` (Batch_006), pitched by 4.57 degrees | 0 | 0.08 m per metre |
| `SlopeCrossing_LevelTable` | 0 | 0.32 m |
| `SlopeRoad_Crest2m` | 0 | 0.08 m |

Kerbs of the left bend: `KerbCurve_RisingInner` at (0, 2, 0) of the bend, `KerbCurve_RisingOuter` at (4.0, -0.928, 0.2513) turned by 210 degrees. For the right bend mirror both.

## What is different

| Subject | V4, wet coast | V5, hillside | V6, repaired |
|---|---|---|---|
| 01 Cobbles | 1601: stone gutter runs slantwise across the road | 2101: bend that climbs, with foot and crest | 2601: closed trench, brown patch, hole with rubble |
| 02 Flags | 1602: falls to a middle row of pierced stones | 2102: five courses lap like shingles, 10 per cent | 2602: broken flags in iron cramps, brick patch |
| 03 Crossing | 1603: raised dry table between two slotted drains | 2103: level table in a street of 8 per cent | 2603: old rail slots filled with wooden blocks |
| 04 Gravel | 1604: one-sided fall, rills, trench of washed stone | 2104: cut into the hill, bank above, bank below | 2604: three holes, filled, bridged and open |
| 05 Earth | 1605: bank of brushwood bundles over marsh | 2105: roots make the steps | 2605: old plank door over a mud hollow |
| 06 Steps | 1606: water runs down a stepped runnel beside the feet | 2106: winding quarter turn round a drum | 2606: every tread from another material |
| 07 Kerb bend | 1607: mouths through the kerb | 2107: rises with the bend | 2607: brick, brown and strapped stones |
| 08 Corner | 1608: cast hood over a gully mouth | 2108: three fan steps to a high pavement | 2608: split stone in iron bands |
| 09 Dropped kerb | 1609: slotted plates over the running gutter | 2109: the whole pavement dips along the kerb | 2609: hinged iron plate on wedges |
| 10 Channel | 1610: open V of slabs with a silt pot | 2110: four pools, each with a lip | 2610: iron pipe spliced into the lost middle |
| 11 Grate | 1611: domed grate in dished stones | 2111: across the whole street | 2611: half old grate, half riveted plate |
| 12 Culvert | 1612: tidal outfall with flap and winch | 2112: stepped drop inlet with a bar hood | 2612: sunk arch on timber centrings |
| 13 Low wall | 1613: sea wall with a curled top | 2113: raking wall, stepped coping | 2613: breach closed with brick |
| 14 Terrace wall | 1614: water stair in a harbour wall | 2114: three planted beds, stepped at small buttresses | 2614: tie rods, wall plates, raking shore |
| 15 Boardwalk | 1615: slats along the run, wave screen | 2115: ramp with cleats and trestle | 2615: boards of all kinds, spliced pile |
| 16 Stone bridge | 1616: tide causeway with three mouths | 2116: skew arch between uneven banks, steps | 2616: iron girders where the arch fell in |
| 17 Hanging bridge | 1617: eye bar chains, open iron deck | 2117: hangs on a slope, rungs on the deck | 2617: trestle under the middle |
| 18 Covered bridge | 1618: copper barrel roof, louvres to the sea | 2118: covered stair, roofs step up | 2618: half new boards, half old shakes with a hole |
| 19 Hairpin | 1619: seeping rock, gutter on the inside | 2119: round bastion on a dry wall | 2619: slumped side on a log crib |
| 20 Stair landing | 1620: drained landing, quarter turn, spout | 2120: stair that forks in front of a niche | 2620: timber flight over the broken one |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1601_SeaRoad_DiagonalGutter | primary | 4 x 4 x 0.19 | 4 x 0 x 0 | 47,530 | 5 | start of the run on the centre line, z = 0 at both ends |
| ORRA-1602_FlagWalk_PiercedSpine | alternate | 2 x 2 x 0.15 | 2 x 0 x 0 | 13,258 | 3 | start of the run on the centre line, z = 0 at both side edges (place at z = 0.12 behind a kerb) |
| ORRA-1603_WetCrossing_DryTable | primary | 4 x 4 x 0.29 | 4 x 0 x 0 | 38,310 | 5 | start of the run on the centre line of the road, z = 0 at both ends |
| ORRA-1604_GravelLane_RubbleDrain | primary | 4 x 4.13 x 0.46 | 4 x 0 x 0 | 44,488 | 2 | start of the run on the centre line, z = 0 at the high side edge (y = -2) |
| ORRA-1604_GravelLane_RubbleDrain_End | companion | 4 x 4.17 x 0.54 | 4 x 0 x 0 | 39,199 | 4 | start of the run on the centre line, z = 0 at the high side edge (y = -2) |
| ORRA-1605_EarthPath_FascineBank | primary | 2.29 x 3.11 x 0.9 | 2 x 0 x 0 | 17,058 | 3 | start of the run on the centre line, z = 0 like the side edges of ORRA-0105; marsh ground at z = -0.42 |
| ORRA-1606_WetSteps_SideRunnel | primary | 3.33 x 2.56 x 2.73 | 2.88 x 0 x 1.28 | 51,909 | 4 | foot of the flight on the walking line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-1607_KerbCurve_ScupperR3 | alternate | 2.47 x 1.37 x 0.34 | one-off | 3,860 | 16 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12; tangent along +X |
| ORRA-1607_ScupperKerb_Straight2m | companion | 2 x 0.5 x 0.34 | 2 x 0 x 0 | 2,988 | 4 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12 |
| ORRA-1608_CornerKerb_GullyMouth | primary | 1.56 x 1.56 x 0.77 | one-off | 3,004 | 8 | start of the first leg, back edge (pavement side) on y = 0, z = 0 road level; road on -Y |
| ORRA-1609_CurbCut_BridgedGutter | alternate | 2.4 x 1.7 x 0.35 | 2.4 x 0 x 0 | 15,669 | 12 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12, the ramp ends at y = 1.7 |
| ORRA-1610_VeeChannel_SiltPot | alternate | 2 x 1.28 x 0.34 | 2 x 0 x 0 | 8,632 | 10 | start of the run on the line of the water, z = 0 at both edges |
| ORRA-1610_VeeChannel_Plain2m | companion | 2 x 1.31 x 0.35 | 2 x 0 x 0 | 6,075 | 4 | start of the run on the line of the water, z = 0 at both edges |
| ORRA-1611_DrainGrate_DomeGully | alternate | 0.75 x 0.75 x 0.27 | 0.72 x 0.72 x 0 | 5,000 | 2 | centre of the grate, z = 0 at the outer edge of the stones |
| ORRA-1612_Outfall_TideFlap | primary | 3.85 x 2.79 x 3.14 | one-off | 52,362 | 8 | centre of the opening at the face of the headwall, z = 0 water bed; water leaves along -Y |
| ORRA-1612_Outfall_TideFlap_Flap | companion | 0.97 x 0.18 x 1.07 | one-off | 4,056 | 1 | middle of the hinge pin; closed position hangs straight down, opens by turning about X (front swings to -Y) |
| ORRA-1612_Outfall_TideFlap_Chain | companion | 0.05 x 0.41 x 1.63 | one-off | 6,720 | 1 | hinge pin of the flap, same point as ORRA-1612_Outfall_TideFlap_Flap |
| ORRA-1613_SeaWall_CurledCoping | primary | 2 x 1.14 x 1.6 | 2 x 0 x 0 | 9,840 | 4 | start of the run (x = 0), foot of the face on y = 0, z = 0 beach level; promenade on +Y at z = 0.85 |
| ORRA-1613_SeaWall_EndPier | companion | 1.13 x 1.36 x 2.22 | 1 x 0 x 0 | 17,184 | 3 | start of the run (x = 0), z = 0 beach level, same reference as ORRA-1613_SeaWall_CurledCoping |
| ORRA-1614_HarbourWall_WaterStair | primary | 4.05 x 2.69 x 3.51 | 4 x 0 x 0 | 53,960 | 12 | start of the run, lower face on y = 0, z = 0 lower grade; upper street at z = 3.2 beyond y = 1.4 |
| ORRA-1614_HarbourWall_Plain2m | companion | 2.04 x 1.62 x 3.51 | 2 x 0 x 0 | 22,152 | 3 | start of the run, lower face on y = 0, z = 0 lower grade; upper street at z = 3.2 beyond y = 1.4 |
| ORRA-1615_SplashWalk_LongSlats | primary | 2 x 2.34 x 3.15 | 2 x 0 x 0 | 19,916 | 3 | start of the run on the centre line, z = 0 at the deck surface; sea side on -Y; piles reach 2.0 m below |
| ORRA-1616_TideCauseway_ThreeMouths | primary | 6.04 x 3.46 x 3.4 | 6 x 0 x 0 | 88,954 | 19 | start of the span on the centre line, z = 0 walking level; foot at z = -1.75 |
| ORRA-1617_ChainBridge_GratingDeck | primary | 12.9 x 2.69 x 3.83 | 9 x 0 x 0 | 56,368 | 33 | start of the span on the centre line, z = 0 path level at both ends |
| ORRA-1618_StormPorch_BarrelRoof | primary | 2.42 x 3.49 x 3.81 | 2.4 x 0 x 0 | 48,118 | 6 | front of the sill on the centre line, z = 0 deck; the bridge goes on along +X |
| ORRA-1618_StormPorch_BarrelBay2m | companion | 2 x 3.39 x 3.52 | 2 x 0 x 0 | 20,392 | 4 | start of the bay on the centre line, z = 0 deck |
| ORRA-1619_Hairpin_RockGutter | primary | 5.62 x 4.85 x 2.93 | one-off | 85,751 | 20 | start of the lower leg on the axis between the legs, z = 0 at the lower joint; both legs leave along -X |
| ORRA-1620_HarbourStair_LandingDrain | primary | 4.33 x 4.34 x 3.26 | one-off | 76,214 | 8 | foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-2101_BendRoad_R6_Left | alternate | 4 x 4.54 x 0.47 | one-off | 15,438 | 6 | start joint on the centre line, z = 0 at the walking surface; tangent along +X |
| ORRA-2101_BendRoad_R6_Right | companion | 4 x 4.54 x 0.47 | one-off | 15,438 | 6 | start joint on the centre line, z = 0 at the walking surface; tangent along +X |
| ORRA-2101_SlopeRoad_Foot2m | companion | 2 x 4 x 0.3 | one-off | 9,934 | 3 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2101_SlopeRoad_Crest2m | companion | 2 x 4 x 0.3 | one-off | 9,934 | 3 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2102_LapFlags_Grade10 | alternate | 2 x 1.49 x 0.46 | 2 x 0 x 0.2 | 5,678 | 2 | start joint on the kerb side (y = 0), z = 0 at the walking surface; +Y towards the houses |
| ORRA-2103_SlopeCrossing_LevelTable | alternate | 4 x 4 x 0.41 | 4 x 0 x 0.32 | 33,918 | 5 | start joint on the centre line of the road, z = 0 at the walking surface |
| ORRA-2104_SidehillLane_CutAndFill | primary | 4 x 5.85 x 3.12 | 4 x 0 x 0.4 | 41,935 | 6 | start joint on the centre line of the lane, z = 0 at the running surface |
| ORRA-2105_FootPath_RootLadder | primary | 2.47 x 3.29 x 1.33 | 2.4 x 0 x 0.6 | 14,124 | 2 | start joint on the centre line, z = 0 at both side edges like ORRA-0105 |
| ORRA-2106_QuarterTurn_WindingSteps | primary | 3.8 x 3.88 x 2.62 | one-off | 33,504 | 14 | middle of the first riser, z = 0 lower grade; tangent along +X, the stair winds to the left |
| ORRA-2107_KerbCurve_RisingInner | alternate | 2.07 x 0.69 x 0.57 | one-off | 1,472 | 4 | start of the arc, back edge (pavement side) on y = 0, z = 0 road level, tangent along +X; road on -Y |
| ORRA-2107_KerbCurve_RisingOuter | companion | 3.99 x 1.2 x 0.57 | one-off | 2,756 | 6 | start of the arc, back edge (pavement side) on y = 0, z = 0 road level, tangent along +X; road on -Y |
| ORRA-2108_CornerKerb_FanSteps | primary | 2.26 x 2.26 x 0.73 | one-off | 6,828 | 5 | start of the first leg, back edge (pavement side) on y = 0, z = 0 road level; road on -Y |
| ORRA-2108_HighKerb_Straight2m | companion | 2 x 0.23 x 0.66 | 2 x 0 x 0 | 3,600 | 1 | start of the run, back edge (pavement side) on y = 0, z = 0 road level; road on -Y, pavement at z = 0.48 |
| ORRA-2108_HighKerb_RunOut | companion | 4.5 x 0.23 x 0.66 | 4.5 x 0 x 0 | 7,456 | 1 | start of the run, back edge (pavement side) on y = 0, z = 0 road level; road on -Y, pavement at z = 0.48 |
| ORRA-2109_CurbCut_AlongTheKerb | alternate | 4 x 1.36 x 0.43 | 4 x 0 x 0 | 19,922 | 4 | start of the kerb run, back edge on y = 0, z = 0 road level; pavement on +Y at z = 0.12 |
| ORRA-2110_StepChannel_Cascade | alternate | 2 x 0.61 x 0.54 | 2 x 0 x 0.24 | 11,573 | 3 | start joint, inner edge of the channel on y = 0, z = 0 at the side stones |
| ORRA-2111_CrossGrate_FullWidth | alternate | 0.6 x 4 x 0.46 | 0.6 x 0 x 0 | 17,292 | 1 | start joint on the centre line of the road, z = 0 at the walking surface |
| ORRA-2112_Culvert_DropInlet | primary | 3.18 x 3.78 x 2.29 | one-off | 47,956 | 10 | centre of the headwall at its water side, z = 0 ground beside the ditch; water arrives along +Y |
| ORRA-2113_RakeWall_SteppedCoping | primary | 2.05 x 0.58 x 1.41 | 2 x 0 x 0.32 | 10,876 | 3 | start of the run (x = 0), front face on y = 0, z = 0 ground at the lower end |
| ORRA-2113_RakeWall_EndPillar | companion | 0.75 x 0.75 x 2.14 | 0.62 x 0 x 0 | 8,856 | 2 | start of the run (x = 0), same front line as ORRA-2113_RakeWall_SteppedCoping, z = 0 ground |
| ORRA-2114_TerraceWall_ThreeBeds | primary | 4 x 2.67 x 3.49 | 4 x 0 x 0.5 | 60,276 | 15 | start of the run, lowest face on y = 0, z = 0 ground at the lower end; upper ground beyond y = 2.16 |
| ORRA-2115_TrestleRamp_Cleated | alternate | 3 x 2.6 x 1.74 | 3 x 0 x 0.36 | 17,916 | 3 | start of the ramp on the centre line, z = 0 at the deck surface |
| ORRA-2115_TrestleRamp_Bent | companion | 0.47 x 2.89 x 2.52 | one-off | 4,976 | 1 | deck centre line, z = 0 at the deck surface (same height as the ramp and deck pieces) |
| ORRA-2116_RampantBridge_Steps | primary | 6.05 x 2.94 x 4.06 | one-off | 96,735 | 21 | lower end of the bridge on the centre line, z = 0 walking level there; foot of the walls at z = -2.1 |
| ORRA-2117_SlopeBridge_RungDeck | primary | 13.07 x 2.71 x 4.97 | one-off | 46,236 | 37 | lower end of the deck on the centre line, z = 0 path level there |
| ORRA-2118_HillGate_SteppedRoofs | primary | 3.15 x 3.44 x 4.27 | one-off | 77,490 | 14 | front of the gate on the centre line, z = 0 street level |
| ORRA-2118_HillGate_Bay | companion | 1.39 x 3.04 x 3.67 | 1.08 x 0 x 0.48 | 25,312 | 5 | foot of the first riser on the centre line, z = 0 level before it |
| ORRA-2119_Hairpin_Bastion | primary | 3.89 x 5.19 x 3.89 | one-off | 81,461 | 30 | joint line of both paths, on the axis between them, z = 0 at the lower path |
| ORRA-2120_ForkStair_TwinFlights | primary | 4.27 x 8.36 x 3.4 | one-off | 93,134 | 13 | foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-2601_CobbleRoad_TrenchAndPatch | primary | 4 x 4 x 0.09 | 4 x 4 x 0 | 56,699 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean walking surface |
| ORRA-2601_CobbleRoad_LooseSetts | companion | 1.67 x 1.34 x 0.48 | one-off | 9,288 | 1 | centre of the heap on the ground |
| ORRA-2602_FlagPath_CrampedFlags | primary | 2 x 2 x 0.09 | 2 x 2 x 0 | 14,612 | 1 | centre of the 2 x 2 m tile, z = 0 at the walking surface (place at z = +0.12 behind a kerb) |
| ORRA-2602_FlagPath_SpareFlags | companion | 1.53 x 1.09 x 0.52 | one-off | 5,568 | 2 | centre of the stack on the ground |
| ORRA-2603_SettCrossing_FilledRails | primary | 4 x 4 x 0.14 | 4 x 0 x 0 | 35,863 | 1 | start joint on the centre line of the road, z = 0 at the walking surface |
| ORRA-2604_GravelLane_FilledHoles | primary | 4.14 x 4 x 0.24 | 4 x 4 x 0 | 42,151 | 1 | centre of the 4 x 4 m tile, z = 0 at both side edges, crown +0.035 |
| ORRA-2605_EarthPath_BoardedMud | primary | 2 x 2 x 0.28 | 2 x 2 x 0 | 17,324 | 2 | centre of the 2 x 2 m tile, z = 0 at both side edges |
| ORRA-2606_MendedSteps_OddTreads | primary | 2.15 x 2.46 x 1.23 | 2 x 0 x 0.8 | 35,577 | 4 | foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-2607_KerbCurve_OddStonesR2 | primary | 1.53 x 0.74 x 0.34 | one-off | 6,880 | 4 | start of the arc, back edge on y = 0, tangent along +X, z = 0 road level |
| ORRA-2607_KerbRun_OddStones2m | companion | 2 x 0.18 x 0.33 | 2 x 0 x 0 | 4,352 | 1 | start of the run, back edge (pavement side) on y = 0, z = 0 road level; road on -Y |
| ORRA-2608_CornerKerb_StrappedQuoin | primary | 1.18 x 1.18 x 0.32 | one-off | 5,384 | 3 | start of the first leg, back edge on y = 0, z = 0 road level; the pavement corner is at (1, 0) |
| ORRA-2609_CurbCut_PlatedRamp | primary | 2.4 x 1.94 x 0.32 | 2.4 x 0 x 0 | 22,188 | 2 | start of the run on the road edge: kerb front on y = 0, z = 0 road level; pavement on +Y at z = 0.12 |
| ORRA-2610_Channel_PipeSplice | primary | 2 x 0.51 x 0.19 | 2 x 0 x 0 | 11,851 | 6 | start of the run on the road edge (y = 0), z = 0 road level |
| ORRA-2611_DrainGrate_RivetedHalf | primary | 0.82 x 0.5 x 0.35 | 0.82 x 0 x 0 | 8,624 | 1 | start corner on the road edge (y = 0), z = 0 road level |
| ORRA-2612_Culvert_ProppedArch | primary | 4.22 x 3.55 x 2.66 | one-off | 75,275 | 8 | centre of the opening at the face of the headwall, z = 0 water bed; water leaves along -Y |
| ORRA-2613_LowWall_BrickBreach | primary | 2 x 0.53 x 1.09 | 2 x 0 x 0 | 15,784 | 1 | start of the run (x = 0), front face line y = 0, z = 0 at the lower grade; retained earth on +Y at z = 0.8 |
| ORRA-2614_TerraceWall_TiePlates | primary | 4 x 1.44 x 3.53 | 4 x 0 x 0 | 36,099 | 3 | start of the run, lower face on y = 0, z = 0 lower grade; retained earth beyond y = 1.4 |
| ORRA-2614_TerraceWall_RakingShore | companion | 0.53 x 2.13 x 2.95 | one-off | 5,532 | 1 | foot of the wall face behind it: y = 0 wall face, z = 0 ground |
| ORRA-2615_Boardwalk_OddBoards | primary | 2 x 2.1 x 2.8 | 2 x 0 x 0 | 19,978 | 5 | start of the run on the centre line, z = 0 at the deck surface; piles reach 2.6 m below |
| ORRA-2615_Boardwalk_BoardStack | companion | 2.15 x 0.94 x 0.35 | one-off | 6,576 | 2 | centre of the stack on the ground |
| ORRA-2616_Footbridge_IronMiddle | primary | 6.05 x 3.06 x 3.03 | 6 x 0 x 0 | 94,139 | 13 | start of the span on the centre line, z = 0 path level at both ends; foot of the walls at z = -2.0 |
| ORRA-2617_RopeDeck_ProppedSpan | primary | 11.63 x 3.01 x 4.25 | one-off | 77,100 | 27 | start of the deck on the centre line, z = 0 path level at both ends |
| ORRA-2618_CoveredBridge_HalfReroofed | primary | 2.88 x 5.73 x 5.38 | 2 x 0 x 0 | 63,294 | 11 | front of the deck on the centre line, z = 0 road level; the bridge continues along +X |
| ORRA-2618_CoveredBridge_ReroofedBay2m | companion | 2 x 4.75 x 5.37 | 2 x 0 x 0 | 52,064 | 9 | front of the deck on the centre line, z = 0 road level; the bridge continues along +X |
| ORRA-2619_Hairpin_SlumpCrib | primary | 4.33 x 4.24 x 3.36 | one-off | 86,950 | 18 | outer edge of the turn on the axis between the legs, z = 0 at the lower leg |
| ORRA-2620_StairLanding_TimberFlight | primary | 4.43 x 3.18 x 2.59 | 4 x 0 x 1.2 | 65,049 | 12 | foot of the flight on the centre line: x = 0 first riser, z = 0 lower grade |

### Notes per asset

* **ORRA-1601_SeaRoad_DiagonalGutter**: Road 4 m wide whose paving falls from both ends to a gutter that crosses it at 58 degrees, 90 mm deep and wide enough for a cart wheel to roll through without a jolt. Water leaves at (3.25, 2.0). Both ends are level, so it goes between the pieces of ORRA-0101, 2101 and 2601. Mirror it with scale Y = -1 for the other direction.
* **ORRA-1602_FlagWalk_PiercedSpine**: Pavement 2 m wide that falls 18 mm to a middle row of pierced stones over a covered drain. The slots are 52 mm wide and 124 mm long, across the walking direction. Dark drain bed included, no hole needed in the ground. Meets ORRA-0102 at the outer edges.
* **ORRA-1603_WetCrossing_DryTable**: Crossing that stays dry: a flagged table 1.44 m wide and 50 mm high between two drains of stone bars (26 mm gaps, 0.30 m wide) that catch the water of the street on both sides. Side slopes 1:5 over 0.26 m with grip ribs for wheels. People cross along Y; put lowered kerbs (ORRA-1609 or 0109) at both ends.
* **ORRA-1604_GravelLane_RubbleDrain**: Lane on wet ground: the whole surface falls 75 mm to one side, rain has cut three rills into it, and a trench 0.6 m wide filled with washed stones between edging slabs takes the water away. Repeats every 4 m. The end piece leads over to ORRA-0104 and 2604; the start of another run is the same piece turned by 180 degrees and mirrored.
* **ORRA-1604_GravelLane_RubbleDrain_End**: Last piece of the drained lane: the trench stops at a headstone with an iron pipe and the surface turns into the profile of ORRA-0104_GravelLane at x = 4. The end piece leads over to ORRA-0104 and 2604; the start of another run is the same piece turned by 180 degrees and mirrored.
* **ORRA-1605_EarthPath_FascineBank**: Trodden path 1.3 m wide on a low bank over marsh: two layers of tied brushwood bundles hold each side, with stakes driven in front. The path surface carries on the wear line of ORRA-0105_EarthPath_A. Reaches 0.6 m below the path so it can stand in shallow water. The grass has wind data.
* **ORRA-1606_WetSteps_SideRunnel**: Steps 1.6 m wide (y -0.98 to 0.62), 8 risers of 0.16 m, treads 0.36 m, with a stepped water runnel along the wall side: every step has a hollowed stone that spills into the next. Octagonal posts and a chain guard the open side. The foot slab leads the water to a drain or gutter. Chain flights at the point `top`. Water is not modelled, only the wet surface. Collision is one ramp through the nosings.
* **ORRA-1607_KerbCurve_ScupperR3**: 45 degree bend with the pavement inside, back edge radius 3.0 m; two pieces make a right angle. Kerb and gutter with a mouth through the kerb, 0.30 m wide and 50 mm high under a grey lintel stone: the gutter empties behind the kerb instead of through a grate in the road. Same section as ORRA-1610_KerbDrain, so the pieces mix.
* **ORRA-1607_ScupperKerb_Straight2m**: Straight 2 m. Kerb and gutter with a mouth through the kerb, 0.30 m wide and 50 mm high under a grey lintel stone: the gutter empties behind the kerb instead of through a grate in the road. Same section as ORRA-1610_KerbDrain, so the pieces mix.
* **ORRA-1608_CornerKerb_GullyMouth**: Street corner with a back edge radius of 1.0 m and legs of 0.4 m. A cast hood 0.92 m long sits in the bend; road water runs in between its seven bars into a dark chamber (included, 0.6 m deep: cut the ground or keep the road tile clear of it). The lifting plate lies on the pavement side, 4 mm above z = 0.12. Kerb section of ORRA-0107, so straight and curved kerbs go on from both ends.
* **ORRA-1609_CurbCut_BridgedGutter**: Lowered kerb with the gutter running on under it: two slotted iron plates carry feet and wheels over the water, then a ramp 1.4 m wide climbs 0.12 m in 1.36 m (1:11) with herringbone ribs that shed rain to the gutter. The kerb flares down over 0.5 m on each side. Ends fit ORRA-1610_KerbDrain and 1607_ScupperKerb.
* **ORRA-1610_VeeChannel_SiltPot**: Open channel of two leaning rows of slabs, 0.84 m wide and 115 mm deep, with a square pot in the middle where the sand settles; an iron plate with a lifting ring covers half of it. For roads without kerbs, at the foot of banks and beside gravel lanes; both edges end flush with the ground in a row of small border stones, overall 1.08 m. Ends match from piece to piece.
* **ORRA-1610_VeeChannel_Plain2m**: The same channel without the pot, for longer runs. For roads without kerbs, at the foot of banks and beside gravel lanes; both edges end flush with the ground in a row of small border stones, overall 1.08 m. Ends match from piece to piece.
* **ORRA-1611_DrainGrate_DomeGully**: Gully for yards, squares and the ends of channels: four stones dished 55 mm to a round throat, with a domed grate of 14 bars that stays open when leaves collect around it. It stands 0.11 m high, so it belongs beside walls and in corners, not in the wheel line. 0.72 x 0.72 m; dark throat included, 0.16 m deep over all.
* **ORRA-1612_Outfall_TideFlap**: Drain mouth below the high water line: a round iron pipe 0.84 m wide in a headwall 3.4 m wide with raking wing walls, a stone apron and a hand winch on the coping. The hinged flap is the companion ORRA-1612_Outfall_TideFlap_Flap, put its pivot on the connection `flap hinge`. The hanging chain is ORRA-1612_Outfall_TideFlap_Chain on the same point. The pipe is dark and closed after 0.8 m.
* **ORRA-1612_Outfall_TideFlap_Flap**: Cast flap 0.97 m across for ORRA-1612_Outfall_TideFlap. Range 0 (closed) to 75 degrees. In the pictures of the headwall it stands 14 degrees open.
* **ORRA-1612_Outfall_TideFlap_Chain**: Chain between the winch and the ring of ORRA-1612_Outfall_TideFlap_Flap. Straight and of the right length for the flap 14 degrees open, as in the pictures. Hide it while the flap stands at another angle.
* **ORRA-1613_SeaWall_CurledCoping**: Low sea wall whose top stones curl 0.34 m towards the water to throw waves back. 1.30 m high from the beach, 0.45 m above the promenade: a seat on the land side. Slots at the foot of the seat let spray water out at two drains per piece. Weed line and salt line are painted in vertex colour. Repeats every 2 m.
* **ORRA-1613_SeaWall_EndPier**: Pillar 1.0 m long that closes the curled wall at its ends, at steps and at changes of direction. Square on all four sides, with a mooring ring towards the water.
* **ORRA-1614_HarbourWall_WaterStair**: High harbour wall with a water stair: rain from the upper street falls through an iron grid, over eleven hollowed lips and into a stone basin at the foot. Not a stair for people. Water itself is not modelled (wet stone only); a water sheet can follow the line from (2, 1.1, 3.0) to (2, -0.05, 0.3). Continue on both sides with ORRA-1614_HarbourWall_Plain2m.
* **ORRA-1614_HarbourWall_Plain2m**: Plain run of the harbour wall beside ORRA-1614_HarbourWall_WaterStair: lower tier 1.7 m, wet planted ledge 0.35 m deep, upper tier to 3.2 m. Plants have wind data. Repeats every 2 m.
* **ORRA-1615_SplashWalk_LongSlats**: Boardwalk for a coast with breaking waves: narrow slats along the run with 20 mm gaps that let spray through, a leaning board screen 1.1 m high on the sea side and a rope rail on the land side. Clear width 1.9 m. Same deck width and height as ORRA-0115 and ORRA-2115. Slats run along the walking direction, so keep wheels off.
* **ORRA-1616_TideCauseway_ThreeMouths**: Low causeway for a tidal flat: 6 m long, 2.8 m wide (2.3 m clear between the kerbs), three arches 1.12 m wide and 1.33 m high that let the tide through, cutwaters on the sea side. The kerb blocks stand 0.18 m apart so waves run off the deck; tall posts mark the edge when the road is under water. Several pieces follow each other at the flat ends.
* **ORRA-1617_ChainBridge_GratingDeck**: Iron footbridge 9 m long hung from chains of flat eye bars over two riveted A frames 3.1 m high. The deck is an open grating of upright bars, so spray and rain fall through; it rises 0.20 m to the middle. Clear width 1.2 m between the stringers, rails at 0.98 m, headroom 2.46 m under the frames. The anchor stones stand beside the path 1.5 m before and behind the span. Static mesh, no sway.
* **ORRA-1618_StormPorch_BarrelRoof**: Entrance of a covered bridge on a windy shore: stone piers, a boarded front under a copper band, and a copper barrel roof whose gutters lead through downpipes to the ground. A drain of stone bars across the threshold keeps street water off the deck. Clear width 2.2 m, headroom 2.25 m. Continue with ORRA-1618_StormPorch_BarrelBay2m and close the far end with the same piece turned by 180 degrees.
* **ORRA-1618_StormPorch_BarrelBay2m**: Repeatable bay behind ORRA-1618_StormPorch_BarrelRoof: copper barrel roof with standing seams on a bent rib, louvres on the weather side (-Y), open rail on the lee side, gutters on both eaves. Clear width 2.26 m, headroom 2.3 m at the sides and 3.0 m in the middle. Beams under the deck are 0.32 m deep and need support every 4 m.
* **ORRA-1619_Hairpin_RockGutter**: Tight turn of a flagged path 1.4 m wide that climbs 1.0 m at an even 10 per cent (4.4 m long, 4.4 m deep). Water that seeps out of the rock at the inside of the turn runs down a hewn gutter and crosses the path under stone bars. Posts with two chains guard the outside. The earth shoulder reaches 1.1 m down to sink into the slope.
* **ORRA-1620_HarbourStair_LandingDrain**: Harbour stair with a quarter turn to the left: 6 risers of 0.16 m, a landing of 2 x 2 m, 6 risers more; 1.92 m rise in total. The landing falls to a drain of stone bars at the foot of the upper flight, and a stone spout in the back wall empties beside it. Pipe rails with ball joints, clear width 1.6 m. Mirror with scale Y = -1 for a turn to the right.
* **ORRA-2101_BendRoad_R6_Left**: 30 degree bend to the left on a radius of 6 m that climbs 8 cm per metre, 0.2513 m in all. Do not pitch it: the climb is built in and the joints stay upright. Between two bends lay ORRA-2101_PitchRoad_1m pieces (Batch_006) pitched by 4.57 degrees; begin with SlopeRoad_Foot2m and finish with SlopeRoad_Crest2m. The courses fan out like the spokes of a wheel. Edges for the left bend: ORRA-2107 RisingInner and RisingOuter; mirror them (scale Y = -1) for the right bend.
* **ORRA-2101_BendRoad_R6_Right**: 30 degree bend to the right on a radius of 6 m that climbs 8 cm per metre, 0.2513 m in all. Do not pitch it: the climb is built in and the joints stay upright. Between two bends lay ORRA-2101_PitchRoad_1m pieces (Batch_006) pitched by 4.57 degrees; begin with SlopeRoad_Foot2m and finish with SlopeRoad_Crest2m. The courses fan out like the spokes of a wheel. Edges for the left bend: ORRA-2107 RisingInner and RisingOuter; mirror them (scale Y = -1) for the right bend.
* **ORRA-2101_SlopeRoad_Foot2m**: Rounded foot: starts level and ends with a slope of 8 cm per metre. Rises 0.08 m over 2 m. Fits the ends of ORRA-2101_BendRoad_R6_Left and of ORRA-2101_PitchRoad pitched by 4.57 degrees. Do not pitch this piece.
* **ORRA-2101_SlopeRoad_Crest2m**: Rounded top: leaves a slope of 8 cm per metre and ends level. Rises 0.08 m over 2 m. Fits the ends of ORRA-2101_BendRoad_R6_Left and of ORRA-2101_PitchRoad pitched by 4.57 degrees. Do not pitch this piece.
* **ORRA-2102_LapFlags_Grade10**: Pavement 1.5 m wide on a slope of 10 per cent. The five courses lap like shallow shingles: each lies flatter (6 per cent) than the street and stands 16 mm over the next one below, which gives the foot a hold in the wet. A shallow runnel of grey stones follows the house wall. The climb is built in, do not pitch the piece; the next one starts at (2, 0, 0.2).
* **ORRA-2103_SlopeCrossing_LevelTable**: Crossing in a street of 8 per cent: a flagged table 1.9 m wide that is almost level (2 per cent) so that people crossing along Y stand straight, with steeper sett ramps (14 to 16 per cent) before and behind it that make up the height. Total rise 0.32 m over 4 m, built in: do not pitch it. Between ORRA-2101 pieces pitched by 4.57 degrees or bends. The kerbs beside it follow the street at 8 per cent; their height over the table varies by up to 45 mm.
* **ORRA-2104_SidehillLane_CutAndFill**: Gravel lane 2.6 m wide cut into a hillside: a toe wall and an earth bank on the upper side (+Y), a ditch at its foot, boulders and a falling bank on the lower side. Climbs 0.40 m over 4 m, built in. Two log bars lead water across to the low side. The joint is the same at both ends: the next piece starts at (4, 0, 0.4). The banks reach from z = -1.0 to +1.4 and are meant to run into the landscape; a plain earth core below closes the ends of the run. Plants have wind data.
* **ORRA-2105_FootPath_RootLadder**: Steep footpath 2 m wide: the roots of an old stump lie across it and hold the trodden earth in four natural steps, 0.60 m rise over 2.4 m. Both ends carry the profile of ORRA-0105_EarthPath_A. Collision is one smooth ramp (14 degrees) that lies up to 60 mm above the hollows. Plants have wind data.
* **ORRA-2106_QuarterTurn_WindingSteps**: Quarter turn of winding steps: 8 risers of 0.16 m round a solid drum, 1.28 m rise. Treads 0.33 m on the walking line (radius 1.7 m), 0.18 m at the drum and 0.49 m outside; clear width 1.6 m. A raking cheek wall 0.45 m high closes the outside. Two pieces make a half turn (next pivot at (1.7, 1.7, 1.28), turned by 90 degrees). Mirror with scale Y = -1 for a turn to the right.
* **ORRA-2107_KerbCurve_RisingInner**: Inner kerb of the climbing bend ORRA-2101_BendRoad_R6_Left: back edge radius 4 m, 30 degrees, climbs 0.2513 m (12 per cent at the inside of the bend). Put its pivot at (0, 2, 0) of the bend. Same section as ORRA-0107 (0.16 x 0.12 m). The climb is built in.
* **ORRA-2107_KerbCurve_RisingOuter**: Outer kerb of the climbing bend ORRA-2101_BendRoad_R6_Left: back edge radius 8 m, 30 degrees, falls 0.2513 m along +X because it is laid from the upper end. On the bend put its pivot at (4.0, -0.928, 0.2513), turned by 210 degrees. Same section as ORRA-0107 (0.16 x 0.12 m). The climb is built in.
* **ORRA-2108_CornerKerb_FanSteps**: Street corner where the pavement lies 0.48 m above the road: three quarter circle steps of 0.16 m (treads 0.36 m) lead up around the corner. Both legs end in the high kerb of ORRA-2108_HighKerb_Straight2m; ORRA-2108_HighKerb_RunOut brings it down to a normal kerb while the road climbs. Fill the pavement behind it at z = 0.48.
* **ORRA-2108_HighKerb_Straight2m**: Kerb 0.48 m high for a pavement that lies above the road: a coping of kerb stones on two courses of facing. Straight run of 2 m, repeats.
* **ORRA-2108_HighKerb_RunOut**: Kerb 0.48 m high for a pavement that lies above the road: a coping of kerb stones on two courses of facing. The pavement stays level while the road climbs 8 cm per metre beside it, so the kerb shrinks from 0.48 m to 0.12 m over 4.5 m; the far end takes ORRA-0107 at z = 0.36.
* **ORRA-2109_CurbCut_AlongTheKerb**: Lowered kerb for a pavement that is too narrow for a ramp across it: the whole pavement, 1.2 m deep, sinks along the street from 0.12 m to 12 mm (1:13), lies level for 1.2 m and climbs again. Ribs on both ramps, iron studs at the crossing point, an upstand of kerb stones along the houses. Ends join ORRA-0107 and pavement at z = 0.12.
* **ORRA-2110_StepChannel_Cascade**: Roadside channel for a slope of 12 per cent: four level pools of 0.5 m, each with a raised lip, so that rain falls from pool to pool instead of racing down. 0.34 m clear, 0.60 m over all, the side stones follow the slope. The climb is built in; the next piece starts at (2, 0, 0.24). For other slopes tilt it by up to 2 degrees.
* **ORRA-2111_CrossGrate_FullWidth**: Grate across a whole street 4 m wide that catches the water running down the slope: four cast panels with slanting bars (gaps 32 mm, so no wheel line falls in) between long border stones. Pitch it with the road pieces, for example under ORRA-2101 at any slope up to 10 degrees. Dark channel included, 0.45 m deep. For feet and carts; the gaps are too wide for walking sticks.
* **ORRA-2112_Culvert_DropInlet**: Upper end of a culvert on the hill side of a road: the ditch falls 1.1 m over three wet steps into a stone well and goes on under the road through a pipe of 0.76 m. A hood of leaning bars keeps branches and people out. Cut a pit 1.45 m deep, 2.0 m wide and 2.7 m long into the ground. Road or lane beyond y = 0.5 at about z = 0.3 to 0.5; the lower end of the culvert can be ORRA-0112, 1112, 1612 or 2612.
* **ORRA-2113_RakeWall_SteppedCoping**: Free standing wall that follows a slope of 16 per cent: the courses run with the ground, the top is stepped, one level coping per metre with a fall of 0.16 m between them. Height over the ground 0.91 to 1.07 m, 0.38 m thick, finished on both sides. The next piece starts at (2, 0, 0.32). Between 13 and 19 per cent sink the foot by up to 0.03 m per metre, or pitch the piece by at most 2 degrees.
* **ORRA-2113_RakeWall_EndPillar**: Square pillar 0.62 m wide and 1.84 m high for the ends, corners and gates of the raking wall. The rising wall may run into it at any height.
* **ORRA-2114_TerraceWall_ThreeBeds**: Three planted terraces of 0.80 m on a hillside that also falls along the wall: every tier steps up by 0.25 m at x = 1 and x = 3, where small buttresses cover the change. The joints lie in a level length; the next piece starts at (4, 0, 0.5). 2.4 m high at the lower end, beds 0.4 m deep with shrubs, ferns, grass and flower spikes (wind data). The upper ground lies at z = 2.4, 2.65 and 2.9.
* **ORRA-2115_TrestleRamp_Cleated**: Boardwalk ramp that climbs 0.36 m over 3 m (12 per cent) with cleats every 0.5 m, knee braced posts and a hand rail on both sides. Joins the decks of ORRA-0115, 1615, 2115 and 2615 at both ends: same width of 2 m, same kick rails. Posts stay upright. Carries itself over 3 m; set ORRA-2115_TrestleRamp_Bent under each joint.
* **ORRA-2115_TrestleRamp_Bent**: Raking trestle 2.6 m high on two stone pads for the joints of the timber ramp and of boardwalks over dry slopes. The top of the cap lies 0.215 m under the deck surface. Sink it into the slope for less height.
* **ORRA-2116_RampantBridge_Steps**: Footbridge between two banks of different height: 6 m long, 1.12 m rise, on one skew arch whose feet stand at different levels (clear span 4.1 m). Seven steps of 0.16 m with long treads of 0.52 m, clear width 2.0 m, solid parapets 0.72 m high that follow the steps. For people only.
* **ORRA-2117_SlopeBridge_RungDeck**: Hanging footbridge between two levels: 9 m span, 1.80 m rise, sag 0.32 m. Every second plank carries a round rung tied on with cord, because the upper half is up to 34 per cent steep. Sides are nets of crossing cords up to a hand rope at 1.0 m; the upper posts are higher and joined by a beam (2.3 m clear). Clear width 1.2 m. Static mesh, no sway. Path joints lie 0.70 m before and behind the span.
* **ORRA-2118_HillGate_SteppedRoofs**: Gate of a covered stair up a hillside: stone piers under a small roof, then two bays whose roofs step up like scales. 6 risers of 0.16 m to z = 0.96; clear width 2.0 m, headroom 2.2 m. Add ORRA-2118_HillGate_Bay at the point `bays` as often as needed. The space under the stair stays open: set it on a slope or a wall.
* **ORRA-2118_HillGate_Bay**: One bay of the covered stair behind ORRA-2118_HillGate_SteppedRoofs: three risers of 0.16 m, posts, rails and its own gable roof. Every bay starts 1.08 m further and 0.48 m higher, so the roofs lap like scales. Clear width 2.0 m, headroom over the nosings 2.2 m.
* **ORRA-2119_Hairpin_Bastion**: Turn of a path on a round bastion that stands out from the slope: 1.75 m wide flagged walk around a planted bed, 0.80 m climb (about 11 per cent on the middle line), dry wall down to z = -1.9 and an iron rail with ball joints around the outside. Both paths leave along -X at y = -1.49 and y = +1.49; the hill lies on that side. Plants have wind data.
* **ORRA-2120_ForkStair_TwinFlights**: Public stair that forks against a hillside wall: one flight of 6 risers, 2.2 m wide, a rest landing with a planted niche, then two side flights of 6 risers, 1.4 m wide (1.1 m clear beside the balustrade), to small landings at z = 1.92. Overall 3.6 m deep plus the wall and 8.2 m wide. Continue on either side with ORRA-1620, 0120 or pavement at that level.
* **ORRA-2601_CobbleRoad_TrenchAndPatch**: Replaces a tile of ORRA-0101_CobbleRoad_Calm_A or B one to one, the stones on all four edges are the same. A trench 0.66 m wide was closed again with squared setts and has sunk by 14 mm, a second opening was closed with four flags of brown stone (one broken), and a hole is filled with rubble and brick ends. Do not repeat it more than once per street.
* **ORRA-2601_CobbleRoad_LooseSetts**: About 45 loose setts left over from a repair, some already cut fresh. Prop for the edge of a mended street.
* **ORRA-2602_FlagPath_CrampedFlags**: Replaces ORRA-0102_FlagPath_A or B, the border stones are the same on all four sides. Two flags broke and are held by flat iron cramps, one place is filled with bricks on edge, one flag is a newer brown stone. Cramps and joints stay under 12 mm.
* **ORRA-2602_FlagPath_SpareFlags**: Spare flagstones on two battens, two more leaning in front, one broken beside it and two unused iron cramps.
* **ORRA-2603_SettCrossing_FilledRails**: Crossing where cart rails were taken out: the two slots, on the same lines as the rails of ORRA-1103, are filled with wooden blocks set on end; four blocks are missing and filled with grit. Beyond the crossing one side was relaid with larger pale setts. A flagged walking strip 1.2 m wide crosses at x = 1.42 to 2.62; two shallow wet dips. Joins the 4 m wide roads at both ends.
* **ORRA-2604_GravelLane_FilledHoles**: Joins ORRA-0104_GravelLane at both ends with the same ruts. Three holes in the ruts: one filled with broken stone and brick, one bridged by a mat of thin logs under two pinned rails (its top 4 to 6 cm above the rut), one still open, wet and 9 cm deep.
* **ORRA-2605_EarthPath_BoardedMud**: Joins ORRA-0105_EarthPath_A at both ends. The worn line has turned into a wet hollow 10 cm deep, bridged by an old plank door with its iron hinges and two loose boards on three cross logs. The boards lie 12 mm above z = 0, about 6 cm above the trodden line before and after them.
* **ORRA-2606_MendedSteps_OddTreads**: Same size and joints as ORRA-0106_MossySteps: 5 risers of 0.16 m, treads 0.40 m, clear width 1.9 m. No tread is like the next: cracked stone held by cramps, two old beams, bricks on edge, new brown stone with an iron nosing, sunken old stone. One side lost its edge stones and is held by boards and stakes.
* **ORRA-2607_KerbCurve_OddStonesR2**: 45 degree arc with a back edge radius of 2.0 m, same section and joints as ORRA-0107_CurvedCurb_R2Outer. Every stone was replaced at another time: a newer brown one, four bricks on end, a split stone under two bolted straps, a sunk one. The pavement lies inside the bend.
* **ORRA-2607_KerbRun_OddStones2m**: Straight run with the same section as ORRA-0107_CurbStraight_2m: old stone, a squared beam that took the place of a lost stone, a newer brown stone, a tilted one.
* **ORRA-2608_CornerKerb_StrappedQuoin**: Tight 90 degree corner with the joints of ORRA-0108_CornerCurb. The corner stone is split and held by two bent iron bands and two cramps over the top; one leg was filled with small setts and a newer brown stone. Pavement inside the corner.
* **ORRA-2609_CurbCut_PlatedRamp**: Kerb that was never lowered: a ribbed iron plate 1.32 m wide lies on three timber wedges and is hinged to the pavement; it reaches 0.74 m into the road with a slope of 15 per cent. Bricks and one brown kerb stone fill older openings. The kerb front is on y = 0; next to ORRA-0107 pieces (back edge on y = 0) shift by 0.16 m. Lip 10 mm at the road, 14 mm at the pavement.
* **ORRA-2610_Channel_PipeSplice**: Same section and joints as ORRA-0110_DrainageChannel (dish 0.34 m, ledge 0.16 m, 70 mm deep). In the middle the dish is lost over 0.9 m: a split iron pipe with three bolted collars carries the water on, packed with stones; part of the ledge is bricks.
* **ORRA-2611_DrainGrate_RivetedHalf**: Drain cover 0.82 x 0.50 m for a gap in an ORRA-0110 or 2610 channel run. One half is the old cast grate with one bar replaced by a stick held with wire, the other half broke away and is closed by a riveted plate with 25 drilled holes. Slots 26 to 34 mm. Dark sump 0.30 m deep included; put a kerb behind it at y = 0.5.
* **ORRA-2612_Culvert_ProppedArch**: Culvert mouth 1.60 m wide that would fall down without help: the crown of the arch dropped by 5 cm and rests on two timber centrings, a crack runs up to the coping, two iron wall plates hold the front together. The upper right corner is rebuilt in brick; the right wing wall slid away and boards, stakes and a raking strut hold the bank. The opening is blocked by the timber (scenery, not a passage). Road level is 2.17 m.
* **ORRA-2613_LowWall_BrickBreach**: Same section and the same end stones as ORRA-0113_LowRetainingWall_A or B, so it can replace one piece of a run. The middle fell out and was closed with bricks, tied to the old stones by four flat irons; the coping there is bricks on edge. One-sided: the +Y side is plain core meant to be buried.
* **ORRA-2614_TerraceWall_TiePlates**: Terrace wall 3.22 m high in two steps whose upper part bulges by 7.5 cm: four round iron wall plates on tie rods, two upright flat irons and a cross bar keep it in place. One area is rebuilt in new brown stone and a squared beam stands in for lost coping stones. Repeats every 4 m; alternate it with ORRA-0114 only with a pier between them, the profiles differ. ORRA-2614_TerraceWall_RakingShore can stand in front of any plain wall 2.6 m high or more.
* **ORRA-2614_TerraceWall_RakingShore**: Raking timber shore for a leaning wall: wall board 2.3 m high, two struts, cross boards, sole beam with wedges on a stone pad. For any plain wall face of 2.6 m or more; set several 2 to 3 m apart.
* **ORRA-2615_Boardwalk_OddBoards**: Joins ORRA-0115, 1615, 2115 and other pieces with the same deck: joists butt at x = 0 and x = 2. Boards of all widths, four of them new or taken from a painted hull, one broken board under a thin iron plate, a short board nailed over a gap, one joist doubled with bolts, half a kick rail renewed. One pile was cut and renewed above the tide line, held by four wooden splints and iron bands. Highest lip on the deck 20 mm.
* **ORRA-2615_Boardwalk_BoardStack**: New and used deck boards 2 m long, stacked with spacers on two bearers.
* **ORRA-2616_Footbridge_IronMiddle**: Stone footbridge whose arch fell in: the two stumps carry a pair of riveted iron girders with cross irons, tie rods and a plank deck; iron rail with ball joints between the old parapets. 6 m long and level, clear width 2.0 m, headroom under the girders 1.5 m above the foot of the walls. Same joints as ORRA-0116 (path level at both ends), so it can replace that bridge.
* **ORRA-2617_RopeDeck_ProppedSpan**: Rope footbridge of 8 m that was propped in the middle when it sagged too far: a timber trestle 2.75 m high splits the sag into two of 0.17 m. New planks between old ones, two hangers replaced by chain, a spliced hand rope on each side, one end post in splints. Clear width 1.2 m, hand rope at 1.0 m. Static mesh, no sway. Path joints lie 0.74 m before and behind the span.
* **ORRA-2618_CoveredBridge_HalfReroofed**: Entrance with the frame of ORRA-0118 (clear width 2.78 m, 3.0 m high; roof, plates and deck stay open and square at x = 2). One roof side has its old mossy shakes and a hole, the other is half covered with new lapped boards; roof ladder over the ridge, a post with a new foot in a strapped scarf joint, an iron plate on the cracked tie beam, a prop outside on the -Y side.
* **ORRA-2618_CoveredBridge_ReroofedBay2m**: Bridge bay of 2 m behind ORRA-2618_CoveredBridge_HalfReroofed or ORRA-0118, any number in a row: new lapped boards on the -Y side, old shakes with a hole on the +Y side, one post with a new foot.
* **ORRA-2619_Hairpin_SlumpCrib**: Turn of a trail that slid away and was built up again: a log crib 1.6 m deep filled with stones carries the outer side, boards bridge the slumped place, boards behind stakes hold the upper leg, rope rail around the outside. Same joints as ORRA-0119_SwitchbackLanding (lower leg at (4, -1, 0), upper leg at (4, 1, 0.8)), climb 0.80 m at about 10 per cent. The back side at x = 4 and both long sides belong into the slope.
* **ORRA-2620_StairLanding_TimberFlight**: Same size and joints as ORRA-0120_StairRestLanding: two flights of 4 risers of 0.15 m with a landing 1.9 m long, rise 1.20 m over 4 m, clear width 2.3 m. The upper stone flight and part of the +Y wall fell down; a timber flight with open risers, braced posts and a hand rail spans the gap, the broken steps lie under it. The landing has a cracked flag held by iron cramps and two newer stones.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_GreyBed | 2.0 | 2048 px | 0.62 x 0.66 x 0.7, everywhere |
| M_BM_LimestoneWeathered_OtherQuarry | 2.0 | 2048 px | 0.98 x 0.8 x 0.6, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_OvenBrick_Weathered | 0.5 | 1024 px | 0.74 x 1.16 x 1.42, everywhere |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PineRaw_Seasoned | 1.0 | 1024 px | 0.76 x 0.84 x 1, everywhere |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SettCalm | 1.0 | 1024 px |  |
| M_BM_SettCalm_Renewed | 1.0 | 1024 px | 1.42 x 1.3 x 1.1, everywhere |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 57 passed clean, 26 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1606_WetSteps_SideRunnel: texel_density: M_BM_BarkFissured: 3.01x the density its 1.0 m tile implies
* ORRA-1609_CurbCut_BridgedGutter: loose_geometry: 1 loose vertices, 0 loose edges
* ORRA-1612_Outfall_TideFlap: texel_density: M_BM_BarkFissured: 2.96x the density its 1.0 m tile implies
* ORRA-1614_HarbourWall_WaterStair: texel_density: M_BM_BarkFissured: 2.97x the density its 1.0 m tile implies
* ORRA-1614_HarbourWall_WaterStair: seam_x: 4 of 673 capped seam vertices are more than 1 mm from the opposite edge (worst 141.7 mm): ends are closed, so a visible step, not a hole
* ORRA-1614_HarbourWall_Plain2m: texel_density: M_BM_BarkFissured: 2.8x the density its 1.0 m tile implies
* ORRA-1614_HarbourWall_Plain2m: seam_x: 4 of 822 capped seam vertices are more than 1 mm from the opposite edge (worst 97.1 mm): ends are closed, so a visible step, not a hole
* ORRA-1615_SplashWalk_LongSlats: seam_x: all 30 open seam vertices lie within 1 mm of the opposite edge; 13 of 31 capped seam vertices are more than 1 mm from the opposite edge (worst 145.6 mm): ends are closed, so a visible step, not a hole
* ORRA-1618_StormPorch_BarrelBay2m: seam_x: all 24 open seam vertices lie within 1 mm of the opposite edge; 73 of 343 capped seam vertices are more than 1 mm from the opposite edge (worst 442.6 mm): ends are closed, so a visible step, not a hole
* ORRA-1619_Hairpin_RockGutter: texel_density: M_BM_BarkFissured: 2.96x the density its 1.0 m tile implies
* ORRA-2102_LapFlags_Grade10: loose_geometry: 8 loose vertices, 0 loose edges
* ORRA-2104_SidehillLane_CutAndFill: texel_density: M_BM_BarkFissured: 2.71x the density its 1.0 m tile implies
* ORRA-2106_QuarterTurn_WindingSteps: texel_density: M_BM_BarkFissured: 2.72x the density its 1.0 m tile implies
* ORRA-2112_Culvert_DropInlet: texel_density: M_BM_BarkFissured: 3.04x the density its 1.0 m tile implies
* ORRA-2113_RakeWall_SteppedCoping: texel_density: M_BM_BarkFissured: 3.72x the density its 1.0 m tile implies
* ORRA-2115_TrestleRamp_Bent: pivot: origin is 0.215 m outside the bounds
* ORRA-2116_RampantBridge_Steps: texel_density: M_BM_BarkFissured: 3.26x the density its 1.0 m tile implies
* ORRA-2120_ForkStair_TwinFlights: texel_density: M_BM_BarkFissured: 2.55x the density its 1.0 m tile implies
* ORRA-2601_CobbleRoad_TrenchAndPatch: seam_y: 2 of 584 open seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm); 1 of 21 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole
* ORRA-2605_EarthPath_BoardedMud: seam_x: 1 of 163 open seam vertices are more than 1 mm from the opposite edge (worst 2.0 mm); all 9 capped seam vertices lie within 1 mm of the opposite edge
* ORRA-2612_Culvert_ProppedArch: texel_density: M_BM_BarkFissured: 3.22x the density its 1.0 m tile implies
* ORRA-2613_LowWall_BrickBreach: texel_density: M_BM_BarkFissured: 3.65x the density its 1.0 m tile implies
* ORRA-2614_TerraceWall_TiePlates: texel_density: M_BM_BarkFissured: 2.72x the density its 1.0 m tile implies
* ORRA-2615_Boardwalk_OddBoards: seam_x: 11 of 27 capped seam vertices are more than 1 mm from the opposite edge (worst 130.9 mm): ends are closed, so a visible step, not a hole
* ORRA-2616_Footbridge_IronMiddle: texel_density: M_BM_BarkFissured: 3.01x the density its 1.0 m tile implies
* ORRA-2618_CoveredBridge_ReroofedBay2m: seam_x: 77 of 77 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole
* ORRA-2619_Hairpin_SlumpCrib: texel_density: M_BM_BarkFissured: 2.9x the density its 1.0 m tile implies
* ORRA-2620_StairLanding_TimberFlight: texel_density: M_BM_BarkFissured: 3.09x the density its 1.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Moving parts

| Part | Movement | Range (tested) |
|---|---|---|
| `ORRA-1612_Outfall_TideFlap_Flap`, pivot on the point `flap hinge` of the headwall | about X, foot outwards | 0 (closed) to 75 degrees |

`ORRA-1612_Outfall_TideFlap_Chain` sits on the same point. It is straight and has the right length only for the flap 14 degrees open, as in the pictures: hide it while the flap stands at another angle.
Nothing else moves. The winch, the hinged plate of 2609, the hanging bridges and all grates are static.

## Materials to set up by hand

* **Tinted instances.** Five materials use the textures of another one with the colour multiplied (linear). Make each a Material Instance with one colour parameter:

| Instance | Textures of | Multiply by |
|---|---|---|
| `M_BM_LimestoneWeathered_OtherQuarry` | `M_BM_LimestoneWeathered` | 0.98 / 0.80 / 0.60 |
| `M_BM_LimestoneWeathered_GreyBed` | `M_BM_LimestoneWeathered` | 0.62 / 0.66 / 0.70 |
| `M_BM_OvenBrick_Weathered` | `M_BM_OvenBrick` | 0.74 / 1.16 / 1.42 |
| `M_BM_PineRaw_Seasoned` | `M_BM_PineRaw` | 0.76 / 0.84 / 1.00 |
| `M_BM_SettCalm_Renewed` | `M_BM_SettCalm` | 1.42 / 1.30 / 1.10 |

* **Wet places** are painted in the red channel of the vertex colour (green moss, blue grime, alpha random). Without the wetness function of `UNREAL_IMPORT.md` the V4 pieces look dry.
* **Water** is not part of any mesh. The notes in the manifest say where it runs in 1606, 1614, 2110 and 2112.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The second UV set `Wind` carries the wind data as in the earlier batches: see `UNREAL_IMPORT.md`.

## Pictures

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes on their
connection points; ground, water and banks in them are stand-ins and not part of the delivery.

## Rebuild

`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests

All in Blender, on the finished FBX files unless said otherwise. `tools/` is the folder beside the batches.

* **Re-import:** 83 files read back and compared with the manifest, 0 errors (`validation/validation_report.md`). The warnings that remain are listed below.
* **Orientation and faces:** every mesh faces outwards; no two faces of 2 cm2 or more lie in the same plane.
* **Joints:** `joints.json` lists 62 joints between the pieces and to Batches 001, 006 and 027 whose outlines must meet; all are within 10 mm. Joints of single boards, kerb stones and stairs have no common outline. There the
  height of the walked surface was compared on both sides (see "Lips made on purpose").
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: 49 walkable pieces, no floor out of reach (`walk_floors.json`). It has no slope limit and
  does not replace a walk in Unreal.
* **Loose parts:** `python Batch_048/loose_parts.py` lists every part that touches nothing. What is left are leaves; pebbles, setts, flags, one board and one cramp that lie on the ground on purpose; and parts with an open joint of up to 16 mm around them, most of them stones.
* **Collision hulls:** 0 with an inward corner. **Wood grain:** 0 boards with the grain across.

Warnings that remain on purpose:

* Bark on thin stems and logs is finer than on a full log (2.5 to 3.7 times the normal texel density).
* End caps of 1614, 1615, 1618, 2615 and 2618 are not the same on both ends; they are hidden when the next piece stands there.
* The pivot of `ORRA-2115_TrestleRamp_Bent` lies on the joint line, 0.2 m outside its own mesh.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, Nanite, wetness, plants and frame cost are untested there.
* **Bridges, walls and props are looks, not calculations.** Sizes were chosen by eye and by comparison with real ones of the kind.
* **Heavy pieces:** 2116 (95,000 triangles), 2616 (94,000), 2120 (93,000), 2619 (87,000), 1619 (86,000), 1616 (85,000), 2119 (81,000). Use Nanite; as ordinary static meshes they need reduced LODs.
* **Many materials:** 2612, 2619 and 2620 have up to 10 slots because the repairs use several kinds of wood, stone and iron. Do not scatter them.
* **V6 pieces are recognisable.** 2601, 2602, 2603 and 2604 have one striking repair each: at most one of a kind per street, between plain tiles.
* **Stairs and stepped paths** have ramps as collision, so feet do not follow the single steps unless foot IK is on.
* **Nothing swings.** 1617, 2117 and 2617 are static, also their ropes and chains.
* Thin parts (chains, net cords, grating bars, rail wires) may shimmer in the distance.
* Terrain pieces (1605, 1619, 2104, 2105, 2114, 2119, 2619) have open backs that belong into the ground. Sink them in or the rear shows.
* Pieces with plants always carry the same plants. Turn or mix them.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1616_TideCauseway_ThreeMouths`, `2116_RampantBridge_Steps`, `2612_Culvert_ProppedArch` and `2616_Footbridge_IronMiddle`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. The bottom of `2116`, which lies in the ground, ends 8 mm higher. Origin, connection points, collision and material names are unchanged.
* `1616_TideCauseway_ThreeMouths`, `2116_RampantBridge_Steps`, `2612_Culvert_ProppedArch` and `2616_Footbridge_IronMiddle`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. In `1616` the wall above the piers now has a core; before, one could see through a joint from one side of the causeway to the other. Origin, size, connection points, collision and material names are unchanged.
* `2620_StairLanding_TimberFlight`: mortar closes the open joint of 2 cm under the coping stones. Origin, size, connection points, collision and material names are unchanged.
* `2612_Culvert_ProppedArch`: mortar lies behind the joints of the side walls in the passage; before, light came through them. Origin, size, connection points, collision and material names are unchanged.
* `1616_TideCauseway_ThreeMouths`: the iron cap of the tide post now has four sides like the post. The piece is 31 mm less deep; origin, connection points, collision and material names are unchanged.
