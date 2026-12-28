# Batch_027 - Roads, stairs and bridges: narrow footpath and wide service versions

Catalog rows **ORRA-0601 to ORRA-0620** (variant V2, narrow pedestrian path) and **ORRA-1102 to ORRA-1120** (variant V3, wider service route). The rows 0602, 0610 and 1101 were made for the
measured Bellmouth streets and are in Batch_011; this batch closes the rest: 37 rows, 49 meshes with companion pieces.

None is a scaled copy of the first set (`ORRA-0101` to `0120`). The narrow pieces are for one person on foot, the wide ones for a hand cart, a tram street or a pipe beside the path.
Two groups follow the project owner's concept pictures: the **stone bridge over the river** (big arch, pier with a round nose under a cone, small flood arch, round green iron door, clamped
green pipe) and the **pipe bridge over the gorge** (stone pylons with green iron heads, thick laid cables, rod hangers, timber deck, water main along one side, copper pipes, caged lamp).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Heights and directions
* **z = 0 is the walking surface**, or the road at a kerb. Pavement level is z = 0.12, kerb profile as in `ORRA-0107` (0.16 m wide); the heavy kerb of `1107` and `1108` is 0.30 m wide and equally high.
* **+X is the direction of the run.** `start` and `end` points in the manifest (`snap.connections`) say where the next piece goes.
* Paths, roads, kerbs, walls and boardwalks with a `module` repeat without a gap along X.

## Bridges
| Bridge | Pieces, in this order | Pivot of each piece on the X axis |
|---|---|---|
| Stone bridge `1116` | flood arch (turned by 180 degrees), pier, span, pier, flood arch | flood arch at 0 (turned), pier 0, span 2, pier 11, flood arch 13 |
| ... longer | add `RiverPier` + `RiverSpan9m` | every 11 m |
| Clamped pipe `1116` | same pivot height as the bridge; its drop ends above the cone of a pier | 2.36 m before the pivot of that pier |
| Pipe bridge `1117` | approach, tower, span 1, 2, 3, tower, approach | 0, 8, 9.6, 17.6, 25.6, 33.6, 35.2 |
| Covered cart bridge `1118` | gate, bays, gate (turned by 180 degrees) | gate 0, bays from 2.45 every 3 m |
| Covered foot bridge `0618` | entrance, bays, entrance (turned) | entrance 0, bays from 1.8 every 2 m |
| Clapper bridge `0616`, wire bridge `0617` | one piece | |

* **Water under the stone bridge** stands at z = -5.0, 4.2 m below the crown of the big arch.
* **Second approach of the pipe bridge:** the main must stay on the +Y side, so the approach cannot simply be turned round. Mirror it (scale Y = -1 after turning by 180 degrees), or end the path at the second tower.
* **The turned flood arch** has its iron door on the other side of the bridge. That is intended.

## Sizes
| Row | Narrow (V2) | Wide (V3) |
|---|---|---|
| 01 Cobbles | lane with middle gutter, 1.6 m | Batch_011 |
| 02 Flags | Batch_011 | cart tracks of dark granite, 4 m |
| 03 Crossing | three stepping stones | flagged walk over a tram street, 4 m |
| 04 Gravel | garden walk with boards, 1.2 m | road with grass centre and ditch, 3.6 m |
| 05 Earth | trodden line in grass | farm track with log gutters, 3 m |
| 06 Steps | seven garden slabs | stepped street with cart ramps, 3.2 m |
| 07 Kerb | garden edging, bend of 1 m | iron-shod heavy kerb, bend of 6 m |
| 08 Corner | guard stone | quarter circle with three chained bollards |
| 09 Dropped kerb | one grooved ramp stone, 1 m | cart entry, 2.7 m |
| 10 Channel | Batch_011 | deep channel with stone covers |
| 11 Drain | stone rosette | twin cast grate |
| 12 Culvert | one stone slab over a ditch | two arches with debris rack |
| 13 Low wall | dry wall with leaning coping | piers and green pipe rails |
| 14 Terrace wall | steps that stick out of the wall | blind arch with seat, 4.3 m high |
| 15 Boardwalk | two planks and one rail | iron frame with trolley rails, 4 m |
| 16 Stone bridge | clapper bridge, three slabs | arch bridge, span 8 m |
| 17 Hanging bridge | wire bridge for one person, 10 m | pipe bridge, 24 m |
| 18 Covered bridge | board gable, 1.5 m clear | stone gate and lattice walls, 3 m clear |
| 19 Hairpin | log steps round a post | cart turn round a planted wall end |
| 20 Stair landing | seat in a wall niche | lamp pillars and planted urns |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0601_LaneCobble_CentreGutter | primary | 2 x 1.6 x 0.22 | 2 x 0 x 0 | 13,698 | 3 | start of the run on the centre line, z = 0 at both side edges |
| ORRA-0603_SteppingStones_LaneCrossing | primary | 2 x 2.4 x 0.35 | 2 x 0 x 0 | 15,788 | 4 | start of the run on the centre line of the lane, z = 0 at the lane edges |
| ORRA-0604_GravelWalk_BoardEdge | primary | 2.04 x 1.63 x 0.41 | 2 x 0 x 0 | 14,269 | 1 | start of the run on the centre line, z = 0 at the walking surface |
| ORRA-0605_GrassPath_TroddenLine | primary | 2.12 x 1.94 x 0.32 | 2 x 0 x 0 | 12,803 | 1 | start of the run on the centre line, z = 0 at both side edges |
| ORRA-0606_GardenSteps_SingleSlabs | primary | 2.61 x 1.76 x 1.72 | 2.38 x 0 x 1.19 | 46,538 | 1 | foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-0607_EdgeStones_CurveR1 | primary | 0.73 x 0.35 x 0.34 | one-off | 1,300 | 3 | start of the run, back edge on y = 0, tangent along +X, z = 0 at the path |
| ORRA-0607_EdgeStones_Straight1m | companion | 0.99 x 0.07 x 0.35 | 1 x 0 x 0 | 1,660 | 3 | start of the run, back edge on y = 0, tangent along +X, z = 0 at the path |
| ORRA-0608_CornerCurb_GuardStone | primary | 1.2 x 1.19 x 0.87 | one-off | 2,200 | 3 | outer corner of the house at lane level; walls run along -X and +Y |
| ORRA-0609_CurbCut_GroovedSlab | primary | 1.6 x 0.79 x 0.31 | 1.6 x 0 x 0 | 6,624 | 3 | kerb line: back edge of the kerb on y = 0, start of the piece at x = 0, z = 0 at the road |
| ORRA-0611_DrainGrate_StoneRosette | primary | 0.45 x 0.45 x 0.32 | one-off | 4,360 | 1 | centre of the stone, z = 0 at the walking surface |
| ORRA-0612_Culvert_SlabCrossing | primary | 2.09 x 2.84 x 1.07 | 1.96 x 0 x 0 | 30,850 | 4 | centre of the crossing on the path axis, z = 0 at the walking surface |
| ORRA-0613_DryWall_LeaningCoping | primary | 2 x 0.48 x 1.05 | 2 x 0 x 0 | 23,660 | 1 | start of the run, front face on y = 0, z = 0 at grade |
| ORRA-0614_TerraceWall_FlyingSteps | primary | 3.06 x 1.23 x 2.09 | 3 x 0 x 0 | 32,752 | 2 | start of the run, foot of the face on y = 0, z = 0 at the lower terrace; upper terrace at z = 1.8 on +Y |
| ORRA-0615_PlankWalk_OneRail | primary | 2 x 0.95 x 1.85 | 2 x 0 x 0 | 4,614 | 2 | start of the run on the centre line, z = 0 at the plank tops |
| ORRA-0616_ClapperBridge_ThreeSlabs | primary | 5.99 x 1.81 x 1.51 | 5.6 x 0 x 0 | 18,084 | 5 | start of the span on the centre line, z = 0 path level at both ends |
| ORRA-0617_WireBridge_Span10m | primary | 14.08 x 1.78 x 2.4 | 10 x 0 x 0 | 17,444 | 25 | start of the deck on the centre line, z = 0 at both ends |
| ORRA-0618_CoveredWalk_Entrance | primary | 2.16 x 2.92 x 3.51 | one-off | 23,104 | 9 | outer edge of the portal on the centre line, z = 0 at the deck; the bridge goes on along +X |
| ORRA-0618_CoveredWalk_Bay2m | companion | 2 x 2.76 x 3.38 | 2 x 0 x 0 | 19,180 | 6 | start of the bay on the centre line, z = 0 at the deck |
| ORRA-0619_PathHairpin_LogSteps | primary | 3.03 x 3.82 x 2.11 | one-off | 25,031 | 15 | turning post on the ground, z = 0 at the lower path; the hillside lies towards -X |
| ORRA-0620_LaneStair_SeatNiche | primary | 4.17 x 1.94 x 2.5 | 4.1 x 0 x 1.32 | 51,524 | 10 | foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade; house wall side on +Y |
| ORRA-1102_FlagRoad_CartTracks | primary | 4 x 4 x 0.24 | 4 x 4 x 0 | 31,546 | 1 | start of the run on the centre line, z = 0 at the walking surface |
| ORRA-1103_TramCrossing_FlaggedWalk | primary | 4 x 4 x 0.18 | 4 x 4 x 0 | 32,784 | 1 | start of the run on the centre line of street and track, z = 0 at the street surface and the rail head |
| ORRA-1104_GravelRoad_GrassCentre | primary | 4.09 x 4.57 x 0.63 | 4 x 0 x 0 | 41,446 | 2 | start of the run on the centre line, z = 0 at the road edges |
| ORRA-1105_EarthTrack_LogGutters | primary | 4.15 x 3.19 x 0.57 | 4 x 0 x 0 | 21,018 | 1 | start of the run on the centre line, z = 0 at both side edges |
| ORRA-1106_SteppedStreet_CartRamps | primary | 3.88 x 3.66 x 1.25 | 3.72 x 0 x 0.75 | 50,277 | 3 | foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-1107_HeavyKerb_CurveR6 | primary | 2.41 x 0.76 x 0.36 | one-off | 2,308 | 4 | start of the run, back edge on y = 0, tangent along +X, z = 0 at the road |
| ORRA-1107_HeavyKerb_Straight2m | companion | 2 x 0.31 x 0.36 | 2 x 0 x 0 | 1,888 | 4 | start of the run, back edge on y = 0, tangent along +X, z = 0 at the road |
| ORRA-1108_CornerKerb_ThreeBollards | primary | 2.31 x 2.31 x 1.21 | one-off | 15,168 | 9 | start of the arc, back edge of the kerb on y = 0, tangent along +X, z = 0 at the road |
| ORRA-1109_CurbCut_CartEntry | primary | 4.4 x 1.26 x 0.94 | 4.4 x 0 x 0 | 20,022 | 7 | kerb line: back edge of the kerb on y = 0, start of the piece at x = 0, z = 0 at the road |
| ORRA-1110_DeepChannel_StoneCovers | primary | 2 x 0.81 x 0.68 | 2 x 0 x 0 | 12,450 | 4 | start of the run on the centre line, z = 0 at the street |
| ORRA-1110_DeepChannel_Open | companion | 2 x 0.81 x 0.56 | 2 x 0 x 0 | 10,046 | 3 | start of the run on the centre line, z = 0 at the street |
| ORRA-1111_DrainGrate_TwinFrame | primary | 1.64 x 0.94 x 0.62 | one-off | 8,584 | 1 | centre of the frame, z = 0 at the street |
| ORRA-1112_Culvert_TwinArch | primary | 8.4 x 4.13 x 3.25 | one-off | 88,910 | 9 | middle of the head wall on its front face (y = 0), z = 0 at the channel bed; water comes from -Y |
| ORRA-1113_PromenadeWall_PierAndRails | primary | 3.1 x 0.6 x 1.5 | 3 x 0 x 0 | 16,392 | 3 | start of the run on the middle line of the wall, z = 0 at grade; the pier stands at the start |
| ORRA-1114_TerraceWall_BlindArch | primary | 4.03 x 1.24 x 4.77 | 4 x 0 x 0 | 78,455 | 7 | start of the run, front face on y = 0, z = 0 at the lower terrace; upper terrace on +Y at z = 4.34 |
| ORRA-1115_CargoBoardwalk_IronFrame | primary | 3 x 4.02 x 4.4 | 3 x 0 x 0 | 21,252 | 6 | start of the run on the centre line, z = 0 at the deck |
| ORRA-1116_StoneBridge_RiverSpan9m | primary | 9 x 5.31 x 6.85 | 9 x 0 x 0 | 153,232 | 13 | start of the span on the centre line, z = 0 at the road |
| ORRA-1116_StoneBridge_RiverPier | companion | 3 x 7.86 x 6.85 | 2 x 0 x 0 | 72,006 | 8 | start of the piece on the centre line, z = 0 at the road |
| ORRA-1116_StoneBridge_FloodArch_RoundDoor | companion | 6.5 x 6.47 x 7.12 | 6.2 x 0 x 0 | 166,466 | 8 | river end of the piece on the centre line, z = 0 at the road; the bank lies towards +X |
| ORRA-1116_StoneBridge_ClampedPipe | companion | 3.62 x 0.53 x 2.51 | one-off | 7,254 | 3 | the same pivot as the bridge pieces: centre line of the road, z = 0 at the road; the pipe hangs on the -Y face |
| ORRA-1117_PipeBridge_Span_1of3 | primary | 8.03 x 3.89 x 5.82 | 8 x 0 x 0 | 46,700 | 4 | start of the piece on the centre line, z = 0 at the deck |
| ORRA-1117_PipeBridge_Span_2of3 | companion | 8.02 x 3.8 x 2.6 | 8 x 0 x 0 | 46,772 | 4 | start of the piece on the centre line, z = 0 at the deck |
| ORRA-1117_PipeBridge_Span_3of3 | companion | 8.03 x 3.9 x 5.82 | 8 x 0 x 0 | 46,772 | 4 | start of the piece on the centre line, z = 0 at the deck |
| ORRA-1117_PipeBridge_Tower | companion | 1.74 x 5.07 x 6.88 | 1.6 x 0 x 0 | 58,334 | 6 | land side of the tower on the centre line, z = 0 at the deck; the span starts at x = 1.6 |
| ORRA-1117_PipeBridge_Approach_Anchors | companion | 8.13 x 5.01 x 5.98 | 8 x 0 x 0 | 56,948 | 6 | land end of the approach on the centre line, z = 0 at the path; the tower follows at x = 8.0 |
| ORRA-1118_CoveredCartBridge_StoneGate | primary | 3.26 x 6.52 x 5.82 | one-off | 108,330 | 17 | outer face of the stone gate on the centre line, z = 0 at the deck; the bridge goes on along +X |
| ORRA-1118_CoveredCartBridge_LatticeBay3m | companion | 3 x 4.57 x 5.35 | 3 x 0 x 0 | 35,252 | 5 | start of the bay on the centre line, z = 0 at the deck |
| ORRA-1119_HairpinLanding_CartTurn | primary | 7.84 x 9.39 x 2.31 | one-off | 67,999 | 28 | centre of the bend, z = 0 at the lower road; the hillside lies towards -X |
| ORRA-1120_StairLanding_LampPillars | primary | 5.55 x 5.24 x 3.45 | 5.48 x 0 x 1.24 | 85,328 | 17 | foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade |

### Notes per asset

* **ORRA-0601_LaneCobble_CentreGutter**: Lane paving 1.6 m wide that falls to a line of long gutter stones in the middle, 42 mm deep. For lanes without pavements: both edges lie at z = 0 against the house walls. Repeats every 2 m.
* **ORRA-0603_SteppingStones_LaneCrossing**: Crossing for a lane that carries rain water: three worn stepping stones level with a 0.12 m pavement, gaps of 0.28 m for cart wheels, wet setts between them.
* **ORRA-0604_GravelWalk_BoardEdge**: Garden walk 1.2 m wide: rolled gravel between timber edging boards on pegs. The boards stand 55 mm above the gravel. Lay it into the terrain with grass at z = -0.03.
* **ORRA-0605_GrassPath_TroddenLine**: Trodden line half a metre wide between grass and small flowers. It swings 75 mm to each side and starts and ends in the middle, so pieces follow each other in any order. The grass has wind data.
* **ORRA-0606_GardenSteps_SingleSlabs**: Garden steps 0.92 m wide, one block per step: 7 risers of 0.17 m, treads 0.34 m, slabs on edge at the sides, moss in the corners. Chain by placing the next pivot at the point `top`. Collision is one ramp through the nosings.
* **ORRA-0607_EdgeStones_CurveR1**: 45 degree arc of radius 1.0 m, the bed lies inside the bend; two pieces make a right angle. Thin slabs set on edge as a border for garden paths and lane corners, 80 mm high. Lighter than the kerb stones of ORRA-0107 and only for places without carts.
* **ORRA-0607_EdgeStones_Straight1m**: Straight metre. Thin slabs set on edge as a border for garden paths and lane corners, 80 mm high. Lighter than the kerb stones of ORRA-0107 and only for places without carts.
* **ORRA-0608_CornerCurb_GuardStone**: Corner of a lane without a pavement: a leaning guard stone with an iron band keeps cart hubs off the house corner, with low foot stones along both walls.
* **ORRA-0609_CurbCut_GroovedSlab**: Dropped kerb for hand carts and wheelchairs, 1.0 m clear: one grooved ramp stone of 7.6 degrees between two cheek stones. It takes 1.6 x 0.62 m out of the pavement; same kerb profile as ORRA-0107 (0.16 wide, 0.12 high).
* **ORRA-0611_DrainGrate_StoneRosette**: Small lane drain: a rosette grate of eight leaves in a stone 0.45 m square, dark pit 0.30 m deep. It sits in the gutter line of ORRA-0601 or in any paving; cut a hole of 0.45 m or let it lie 3 mm proud.
* **ORRA-0612_Culvert_SlabCrossing**: A footpath over a brook on three big lintel slabs: opening 0.62 m wide and 0.61 m high, open right through. Path 1.3 m wide along X, water along Y at z = -0.84. Set the banks against the ends of the front walls.
* **ORRA-0613_DryWall_LeaningCoping**: Free-standing garden wall laid dry, both sides faced, 0.42 m thick and 0.87 m high, with a coping of upright leaning stones. No mortar bed: small gaps show the dark core.
* **ORRA-0614_TerraceWall_FlyingSteps**: Terrace wall 1.8 m high with eight stone steps that stick out of the face: rise 0.20 m, run 0.27 m, 0.62 m wide, the coping is the ninth step. Collision of the stair is one ramp. Ends match from piece to piece; for a wall without steps use ORRA-0114 or repeat this one with a different length.
* **ORRA-0615_PlankWalk_OneRail**: Plank walk through reeds and wet meadow: two planks on driven posts, 0.55 m wide, one pole as a hand rail 0.52 m beside the middle, so a player capsule passes. Posts reach z = -0.85; the wet ground may lie between -0.2 and -0.6.
* **ORRA-0616_ClapperBridge_ThreeSlabs**: Old foot bridge of three single slabs on two stacked piers, 1.0 m wide, 5.6 m long, without a rail. Openings 1.3 and 1.1 m wide; stream bed at z = -1.05 to -1.35, about 0.8 m headroom for the water.
* **ORRA-0617_WireBridge_Span10m**: Light wire bridge for one person at a time: 10 m between two green iron frames, three planks, 0.66 m wide, two hand wires on each side. The deck rises 0.16 m in the middle. Static mesh; it does not swing. Anchor stones stand 1.7 m behind the frames.
* **ORRA-0618_CoveredWalk_Entrance**: Entrance of the covered foot bridge: boarded gable, barge boards, two stone cheeks, threshold stone and a small lantern. Follow with CoveredWalk_Bay2m; the same piece turned by 180 degrees closes the other end.
* **ORRA-0618_CoveredWalk_Bay2m**: Repeating 2 m bay of the covered foot bridge: clear width 1.47 m, headroom 2.2 m, two 0.16 x 0.24 m beams below. As a bridge it carries about 6 m between supports by eye; that is a look, not a calculation.
* **ORRA-0619_PathHairpin_LogSteps**: Hairpin of a footpath, 1.2 m wide: five earth steps held by logs turn round an old post and climb 0.64 m; low dry stone edge on the outside. Lower and upper path both leave towards -X, 1.64 m apart.
* **ORRA-0620_LaneStair_SeatNiche**: Lane stair 1.2 m wide with a resting place: 4 steps, a landing of 1.7 m with a stone seat in a wall niche, 4 steps. Rise 0.165 m, total 1.32 m. The niche needs 0.72 m of depth behind the wall line at y = 0.6; iron hand rail on the open side.
* **ORRA-1102_FlagRoad_CartTracks**: Paved service road 4.0 m wide: pale flags with two tracks of long dark granite for cart wheels, 1.48 m apart (middle to middle), worn 6 mm deep. The stones run on from piece to piece, so it repeats every 4 m along X. Kerbs of ORRA-0107 cover the outer 0.16 m.
* **ORRA-1103_TramCrossing_FlaggedWalk**: Pedestrian crossing over a tram street: pale flagged strip 2.04 m wide between two stone edges, wet setts before and after, grooved rails flush with the street (gauge 0.76 m). Fits between StreetTrack_InSetts pieces of ORRA-0913 and road tiles 4 m wide; people cross along Y.
* **ORRA-1104_GravelRoad_GrassCentre**: Service road of rolled gravel 3.6 m wide with a strip of grass in the middle, two wheel ruts and an open ditch on the -Y side (0.36 m deep, middle at y = -2.10). The grass has wind data. Repeats every 4 m.
* **ORRA-1105_EarthTrack_LogGutters**: Farm track of packed earth, 3.0 m wide, with deep cart ruts and two slanting log gutters that lead rain water off the track (towards -Y at the lower end). Made for slopes: turn it about its start edge by up to 8 degrees.
* **ORRA-1106_SteppedStreet_CartRamps**: Stepped street for people and hand carts, 3.2 m wide: 6 low steps of 0.125 m with 0.62 m paved treads, two dark granite ramps for the wheels 1.48 m apart. Slope 11.4 degrees. Chain by placing the next pivot at `top`. Collision is one ramp.
* **ORRA-1107_HeavyKerb_CurveR6**: Arc of 22.5 degrees with a back edge radius of 6.0 m, pavement inside the bend; four pieces make a quarter circle. Heavy kerb for service roads and quays: stones 0.30 m wide, 0.12 m high, the road edge shod with a riveted iron angle against wheels.
* **ORRA-1107_HeavyKerb_Straight2m**: Straight 2 m. Heavy kerb for service roads and quays: stones 0.30 m wide, 0.12 m high, the road edge shod with a riveted iron angle against wheels.
* **ORRA-1108_CornerKerb_ThreeBollards**: Street corner of a service road: quarter circle of the heavy kerb (back edge radius 2.0 m), two rings of flags and three stone bollards with chains that keep carts off the pavement. Ends continue with HeavyKerb_Straight2m.
* **ORRA-1109_CurbCut_CartEntry**: Entrance for carts across a pavement: 2.7 m wide sett ramp with slanting flanks, lowered kerb with a 22 mm lip, two guard stones. It takes 4.4 x 1.1 m out of the pavement; kerb profile 0.16 x 0.12 m like ORRA-0107.
* **ORRA-1110_DeepChannel_StoneCovers**: Deep street channel for a service road: 0.50 m wide and 0.45 m deep between long edge stones. Closed with five stone covers 85 mm thick, the middle one with two lifting rings; carts can cross. Cut the street at 0.82 m width. Open and covered pieces follow each other in any order.
* **ORRA-1110_DeepChannel_Open**: Deep street channel for a service road: 0.50 m wide and 0.45 m deep between long edge stones. Open version; put a water surface at the point `water`. Cut the street at 0.82 m width. Open and covered pieces follow each other in any order.
* **ORRA-1111_DrainGrate_TwinFrame**: Large street drain: two hinged cast grates with wavy bars and lifting rings in a stone surround of 1.64 x 0.94 m, pit 0.5 m deep with a silt bucket. The grates are part of the mesh and do not open. Cut the street to the outer size.
* **ORRA-1112_Culvert_TwinArch**: Head of a double culvert under a service road: two round arches of 1.44 m, round nose on the middle pier, leaning debris rack, wing walls and a pipe railing. The barrels are 2.4 m deep and open at the back: a second piece turned by 180 degrees makes a full crossing under a 4.8 m road (road surface at z = 2.02).
* **ORRA-1113_PromenadeWall_PierAndRails**: Low wall along a promenade or terrace: stone pier with a ball on top every 3 m, plinth wall 0.54 m high, two green iron pipe rails with ball joints. Close the end of a run with one more pier (the next piece cut short) or a house wall.
* **ORRA-1114_TerraceWall_BlindArch**: High terrace wall with one blind arch and a stone seat per 4 m bay, 4.2 m plus coping, 0.9 m thick. Climbers hang over the edge and have wind data. The back is plain and is meant to be buried.
* **ORRA-1115_CargoBoardwalk_IronFrame**: Cargo boardwalk 4.0 m wide on a green iron frame: joists, cross beam and two screw piles per 3 m bay, rails for a hand trolley (0.66 m between the rails), pipe railing on the land side, curb beam on the water side. Piles reach z = -3.4.
* **ORRA-1116_StoneBridge_RiverSpan9m**: River span of the wide stone bridge: road 4.2 m between parapets, opening 8.0 m, crown 0.75 m below the road. Water is meant to stand at z = -5.0, which leaves 4.2 m of headroom for boats. Chain: FloodArch_RoundDoor, RiverPier, RiverSpan, RiverPier and so on; every end fits every other end.
* **ORRA-1116_StoneBridge_RiverPier**: Pier of the wide stone bridge, 2.0 m long, with round cutwaters on both sides under cones of wedge stones. Goes between two spans, or between a span and the flood arch.
* **ORRA-1116_StoneBridge_FloodArch_RoundDoor**: Bank end of the wide stone bridge: flood arch 2.4 m wide, then the solid abutment with a round iron service door on the -Y side (1.6 m, closed, part of the mesh) and three rough steps. For the other bank turn the piece by 180 degrees; the door then faces the other side.
* **ORRA-1116_StoneBridge_ClampedPipe**: Pipe clamped to the side of the bridge: level run, slanting run and a drop that ends 0.23 m above the cone of a pier when the pivot is placed 2.36 m before the pivot of the pier. Outer diameter 0.34 m.
* **ORRA-1117_PipeBridge_Span_1of3**: Part 1 of 3 of the 24 m span of the pipe bridge: 2.1 m wide timber deck on green iron beams, hung every 2 m from two thick laid cables, water main of 0.60 m along the +Y side. The cable height belongs to this place in the span, so keep the order 1, 2, 3. Static mesh; it does not swing.
* **ORRA-1117_PipeBridge_Span_2of3**: Part 2 of 3 of the 24 m span of the pipe bridge: 2.1 m wide timber deck on green iron beams, hung every 2 m from two thick laid cables, water main of 0.60 m along the +Y side. The cable height belongs to this place in the span, so keep the order 1, 2, 3. Static mesh; it does not swing.
* **ORRA-1117_PipeBridge_Span_3of3**: Part 3 of 3 of the 24 m span of the pipe bridge: 2.1 m wide timber deck on green iron beams, hung every 2 m from two thick laid cables, water main of 0.60 m along the +Y side. The cable height belongs to this place in the span, so keep the order 1, 2, 3. Static mesh; it does not swing.
* **ORRA-1117_PipeBridge_Tower**: Tower of the pipe bridge: two stone pylons 4.9 m high with riveted iron heads and saddles for the cables, clear passage 2.4 x 3.7 m, louvred opening, caged lamp, copper pipes. The main goes through the +Y pylon. For the other bank use the piece as it is, its two ends are alike (the lamp side then looks to the river).
* **ORRA-1117_PipeBridge_Approach_Anchors**: Approach of the pipe bridge with the back stays: paved path 8 m long, two anchor stones with iron sockets, the main on stone saddles beside the path. Turn it by 180 degrees for the other bank only if the pipe may end there: turned, the pipe lies on the other side.
* **ORRA-1118_CoveredCartBridge_StoneGate**: Gate of the covered cart bridge: stone gable with a round arch 3.24 m wide and 3.37 m high, guard stones, hanging lantern, and the first 1.65 m of the timber bridge. Follow with LatticeBay_3m and close with a second gate turned by 180 degrees.
* **ORRA-1118_CoveredCartBridge_LatticeBay3m**: Repeating 3 m bay of the covered cart bridge: lattice side walls 3 m high, wheel planks 1.48 m apart, kerb beams, green iron roof with standing seams. Clear width 2.97 m between the kerb beams, headroom 3.1 m.
* **ORRA-1119_HairpinLanding_CartTurn**: Hairpin for carts: gravel road 3.0 m wide that turns round a planted wall end and climbs 1.1 m in the bend; both arms are level and leave towards -X, 4.9 m apart. Rough kerb and five guard stones on the outside. Steepest place in the wheel tracks about 11 degrees.
* **ORRA-1120_StairLanding_LampPillars**: Public stair 4.2 m wide with a landing of 2.6 m between two flights of four steps (0.155 m rise, 0.36 m tread, 1.24 m in all). Stone cheek walls, four pillars: two with green lanterns, two with planted clay urns.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SettCalm | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 31 passed clean, 18 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0601_LaneCobble_CentreGutter: loose_geometry: 5 loose vertices, 0 loose edges
* ORRA-0605_GrassPath_TroddenLine: texel_density: M_BM_BarkFissured: 4.74x the density its 1.0 m tile implies
* ORRA-0606_GardenSteps_SingleSlabs: texel_density: M_BM_BarkFissured: 2.63x the density its 1.0 m tile implies
* ORRA-0612_Culvert_SlabCrossing: texel_density: M_BM_BarkFissured: 2.77x the density its 1.0 m tile implies
* ORRA-0613_DryWall_LeaningCoping: seam_x: 7 of 650 capped seam vertices are more than 1 mm from the opposite edge (worst 43.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0614_TerraceWall_FlyingSteps: texel_density: M_BM_BarkFissured: 3.23x the density its 1.0 m tile implies
* ORRA-0615_PlankWalk_OneRail: texel_density: M_BM_RopeFibre: 2.74x the density its 0.125 m tile implies
* ORRA-0617_WireBridge_Span10m: uv_area: 132 of 17444 triangles (0.76%) have no UV area
* ORRA-0618_CoveredWalk_Bay2m: seam_x: 21 of 21 capped seam vertices are more than 1 mm from the opposite edge (worst 1380.5 mm): ends are closed, so a visible step, not a hole
* ORRA-0619_PathHairpin_LogSteps: texel_density: M_BM_BarkFissured: 2.64x the density its 1.0 m tile implies
* ORRA-0620_LaneStair_SeatNiche: texel_density: M_BM_BarkFissured: 3.57x the density its 1.0 m tile implies
* ORRA-1102_FlagRoad_CartTracks: degenerate_triangles: 2 of 31546 triangles have (near) zero area
* ORRA-1102_FlagRoad_CartTracks: loose_geometry: 2 loose vertices, 0 loose edges
* ORRA-1104_GravelRoad_GrassCentre: seam_x: 1 of 169 open seam vertices are more than 1 mm from the opposite edge (worst 2.8 mm); all 9 capped seam vertices lie within 1 mm of the opposite edge
* ORRA-1110_DeepChannel_StoneCovers: loose_geometry: 2 loose vertices, 0 loose edges
* ORRA-1110_DeepChannel_StoneCovers: seam_x: 11 of 475 capped seam vertices are more than 1 mm from the opposite edge (worst 101.9 mm): ends are closed, so a visible step, not a hole
* ORRA-1110_DeepChannel_Open: seam_x: 12 of 465 capped seam vertices are more than 1 mm from the opposite edge (worst 101.0 mm): ends are closed, so a visible step, not a hole
* ORRA-1116_StoneBridge_ClampedPipe: pivot: origin is 2.520 m outside the bounds
* ORRA-1117_PipeBridge_Approach_Anchors: normals: 0 zero-length/non-finite, 1.46% of corners oppose their face
* ORRA-1118_CoveredCartBridge_LatticeBay3m: seam_x: all 112 open seam vertices lie within 1 mm of the opposite edge; 240 of 240 capped seam vertices are more than 1 mm from the opposite edge (worst 61.5 mm): ends are closed, so a visible step, not a hole

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Tinted instance:** `M_BM_IronPaintGreen_MainPipe` uses the textures of `M_BM_IronPaintGreen` with the colour multiplied by 0.96 / 1.27 / 1.48 (linear). Make it a Material Instance with one colour parameter, the same as in Batch_023.
* **Glass and flame:** lamp panes (`M_BM_LampGlass`) have no texture and need a translucent material; Nanite does not render translucent sections. `M_BM_LampGlow` is emissive. Every lamp has a `light` point for a warm point light.
* **Water** is not part of the meshes. The points `water` in the manifest give the level.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
on their connection points; ground, water and banks are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 49 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: 24 walkable pieces pass. Tested were the steps `0606`, `0614`, `0619`, `0620`,
  `1106`, `1119` and `1120` from the lower to the upper level, the boardwalks `0615` and `1115`, the cart entry `1109` and every piece of the bridges `0616`, `0617`, `0618`, `1116`, `1117` and `1118`.
  The test counts single steps as floors only with `--least .05`. It has no slope limit and does not replace a walk in Unreal.
* **Found by this test and changed:** the hand rail of the plank walk `0615` stood too close; it is now 0.52 m beside the middle line, so a player capsule passes.

## Known weak points
* Nothing here has been seen in Unreal.
* **Bridges are looks, not calculations.** Sizes were chosen by eye and by comparison with real bridges of the kind.
* **Nothing moves.** The hanging bridges do not swing, grates and the round iron door do not open.
* **The big stone bridge pieces are heavy** (see the triangle table): use Nanite. As ordinary static meshes they need reduced LODs.
* **Joints between different pieces** are straight vertical joints. Between the parts of the stone bridge a fine line can be seen in the parapet when the light is low.
* **Stepped streets and stairs** have a ramp as collision, so feet do not follow the single steps unless foot IK is on.
* Thin parts (hangers, hand wires, chains, rack bars) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1116_StoneBridge_RiverSpan9m`, `1116_StoneBridge_FloodArch_RoundDoor` and `1112_Culvert_TwinArch`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. In both bridge pieces mortar faces that shared a plane with stones are gone. Origin, size, connection points, collision and material names are unchanged.
* `1116_StoneBridge_RiverSpan9m`, `1116_StoneBridge_RiverPier` and `1116_StoneBridge_FloodArch_RoundDoor`: the mortar behind the stones of both parapets now reaches the end of the piece; before, it stopped 3 to 5 cm short and one could see through the joint between two pieces. Origin, size, connection points, collision and material names are unchanged.
* `1116_StoneBridge_RiverPier`: on one of the two round noses the stones of the ledge were turned the wrong way and stood out like teeth; they now form an even ring, and mortar lies close behind the stones of the cone, so no light comes through. The outer size changes by 1 mm.
* `1114_TerraceWall_BlindArch`: the stones on the underside of the small arch lie on the curve as well, the open joint of 8 cm where the arch starts is closed by a full course, and the string course no longer shares a plane with the wall. Origin, size, connection points, collision and material names are unchanged.
* `1119_HairpinLanding_CartTurn`: the planted middle had two earth surfaces in the same plane, which showed as a black patch; one now lies 4 mm lower. Origin, size, connection points, collision and material names are unchanged.
* `1116_StoneBridge_RiverSpan9m`, `1116_StoneBridge_FloodArch_RoundDoor`, `1112_Culvert_TwinArch`, `1114_TerraceWall_BlindArch` and `1118_CoveredCartBridge_StoneGate`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. In `1118` the stones on the underside of the arch now lie on the curve as in the other bridges. Origin, size, connection points, collision and material names are unchanged.
* `0620_LaneStair_SeatNiche` and `1120_StairLanding_LampPillars`: the side blocks of the niche, the cheek walls and the pillars now have mortar inside, so no light comes through the joints. Origin, size, connection points, collision and material names are unchanged.
* `0620_LaneStair_SeatNiche`: mortar closes the slits under the stone slab of the niche and under the upper steps. `1114_TerraceWall_BlindArch`: the mortar now reaches the coping, so no line of light shows under it. Origin, size, connection points, collision and material names are unchanged.
