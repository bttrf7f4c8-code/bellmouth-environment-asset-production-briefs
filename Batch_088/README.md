# Batch_088 - Garden path by the iron loggia

Pieces for the garden concept picture: a curved path of worn flags with a small stream beside it, a green iron loggia under ribbed glass, a stone garden house with a clay roof, a heavy gate under a fig tree, planting beds, a garden table. **43 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Path, kerb and stream
All pieces of this group share one origin line: the joint between path and kerb. The run goes along +X, the path lies at y = -2 to 0, the kerb at 0 to 0.20, the stream at 0.20 to 1.30. Walking surface z = 0. The bends turn left by 30 degrees with a radius of 6 m; the next piece starts at (3, 0.804), turned by 30 degrees.

| Piece | Use |
|---|---|
| `0102_GardenFlags_Straight4m`, `_BendLeft30` | the path, 2 m wide |
| `0102_GardenFlags_Court4x4` | wide paving in front of the terrace; joins the outer edge of the path |
| `0102_GardenFlags_CourtFiller30`, `_CourtWedge30` | close the gaps between straight courts at the bend |
| `0107_MossyKerb_Straight4m`, `_BendLeft30` | rounded long stones with moss between path and stream |
| `0141_GardenRill_Straight4m`, `_BendLeft30` | stream bed with stone lining, 0.5 m of water |
| `0141_GardenRill_Falls4m` | the same with two falls of 0.16 m. **Its far end lies 0.32 m higher**; the water flows towards the origin |
| `0141_GardenRill_Water4m`, `_WaterBend30`, `_WaterFalls4m` | the water for these three, separate meshes |
| `0141_GardenRill_CulvertMouth` | stone mouth where the stream goes under the ground |
| `0141_StreamBoulder_MossCap` | mossy boulder for the bank |

## 2. Loggia and garden room
Raster 2.4 m along +X. Origin on the axis of the first column, terrace floor at z = 0; the path lies 0.45 m lower.

| Piece | Place at | Use |
|---|---|---|
| `0216_GardenLoggia_StartFrame` | 0 | closes the start |
| `0216_GardenLoggia_GlazedBay`, `_DoorBay` | 0, 2.4, 4.8 ... | bays with a column, curved ribs, ribbed glass and a glazed wall; the door bay is open |
| `0216_GardenLoggia_DoorLeaf` | connection points `hinge left`, `hinge right` | two per door bay |
| `0216_GardenLoggia_EndColumn` | 2.4 x number of bays | closes the end |
| `0216_GardenLoggia_Steps` | (3.6, -0.35) for a door in the second bay | three steps down to the path |
| `0216_GardenRoom_ClayBay4m8` | 0, 4.8, 9.6 ... | room behind two bays with clay roof |
| `0216_GardenRoom_StartWall`, `_EndWall` | first and last end | end walls of the room |
| `0280_BracketClock_RoundEars` | on a column, 2.75 m high | two-faced brass clock |

**Glass:** `M_BM_RibbedGlass` is new. Its waves are in the normal map; use the glass of the game with this normal map and roughness 0.20. **Light:** give each lamp of the room a warm point light of about 60 cm reach.

## 3. Garden house
| Piece | Place at | Use |
|---|---|---|
| `0008_GardenHouse_StoneClayHip` | 0, 0, 0 | closed shell, **not enterable**, 12.4 x 7.8 m |
| `0038_ShutterRow_FourLouvred` | (0.95, 0, 3.62) | four pairs of louvred shutters in one frame |
| `0239_LeanToPorch_ClayBraced` | (0.35, 0, -0.18) | porch with braced posts and clay tiles |
| `0277_PorchWashLine_FiveCloths` | under the porch | five cloths on a line |
| `0197_WhiteClimber_HouseCorner` | (12.4, 0, -0.18) | climber round the corner of the house |

## 4. Gate, table and plants
| Piece | Use |
|---|---|
| `0215_GardenGate_HeavyRingLatch`, `0215_GardenPier_RoughBlocks` | gate 1.30 m wide, turns about its origin; the pier has two iron pins and the connection point `gate` |
| `0271_GardenTable_EndBoards2m`, `0310_GardenChair_SlatBack` | grey oak table and chair |
| `0202_PlanterWall_Straight2m4`, `_Curve90`, `0202_PlanterBed_Soil2m4`, `_SoilQuarter` | low bed walls of rough stones and the soil behind them |
| `0166_FigTree_BroadLeavesOverPath` | old fig; one limb reaches 3.6 m out over the path |
| `0166_CitrusTree_ClayPot` | citrus tree in a pot |
| `0171_GardenShrub_FreshGreen`, `0188_Rosemary_TallPaleBlue`, `0193_WhiteFlowers_Cushion` | plants for beds and bank |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0216_GardenLoggia_GlazedBay | companion | 2.89 x 3.14 x 5.56 | 2.4 x 0 x 0 | 51,798 | 13 | on the terrace floor at the axis of the first column; the garden lies at -Y (Unreal: +Y) |
| ORRA-0216_GardenLoggia_DoorBay | companion | 2.82 x 3.14 x 5.56 | 2.4 x 0 x 0 | 44,540 | 14 | on the terrace floor at the axis of the first column; the garden lies at -Y (Unreal: +Y) |
| ORRA-0216_GardenLoggia_DoorLeaf | companion | 0.92 x 0.18 x 2.33 | one-off | 6,128 | 1 | hinge line at the foot of the leaf; the leaf extends along +X |
| ORRA-0216_GardenLoggia_StartFrame | companion | 0.37 x 3.13 x 5.54 | one-off | 16,688 | 2 | origin of the first bay (axis of its first column, terrace floor); the piece lies on its -X side |
| ORRA-0216_GardenLoggia_EndColumn | companion | 0.49 x 3.13 x 5.54 | one-off | 17,468 | 5 | axis of the last column on the terrace floor (end of the last bay); the stone end lies on its +X side |
| ORRA-0216_GardenLoggia_Steps | companion | 1.9 x 1.03 x 0.56 | one-off | 5,880 | 1 | middle of the edge of the terrace, on the terrace floor; the steps go down towards -Y |
| ORRA-0216_GardenRoom_ClayBay4m8 | companion | 4.86 x 4.02 x 7.32 | 4.8 x 0 x 0 | 96,984 | 6 | same origin as the bays: axis of the first column on the terrace floor |
| ORRA-0216_GardenRoom_EndWall | companion | 0.41 x 3.84 x 7.33 | one-off | 46,070 | 1 | same origin as the bays: axis of the column on the terrace floor; the wall lies on the +X side (end of the run) |
| ORRA-0216_GardenRoom_StartWall | companion | 0.41 x 3.85 x 7.33 | one-off | 46,474 | 1 | same origin as the bays: axis of the column on the terrace floor; the wall lies on the -X side (start of the run) |
| ORRA-0008_GardenHouse_StoneClayHip | companion | 13.59 x 8.99 x 10.37 | one-off | 174,924 | 23 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0038_ShutterRow_FourLouvred | companion | 9.76 x 0.18 x 2.79 | one-off | 34,296 | 1 | lower left corner of the row on the wall face (y = 0); the row hangs in front of it, garden side to -Y (Unreal: +Y) |
| ORRA-0239_LeanToPorch_ClayBraced | companion | 8.71 x 3.01 x 4.01 | one-off | 76,632 | 5 | on the wall face (y = 0) at the left end, z = 0 = ground; the porch stands towards -Y (Unreal: +Y) |
| ORRA-0277_PorchWashLine_FiveCloths | companion | 5.65 x 0.27 x 1.69 | one-off | 20,140 | 0 | left hook at the height of the line (hang it 2.2 to 2.4 m above the ground) |
| ORRA-0102_GardenFlags_Straight4m | companion | 4 x 2 x 0.27 | 4 x 0 x 0 | 3,737 | 1 | start of the run on the kerb side (y = 0), z = 0 = walking surface; the path lies at -Y |
| ORRA-0102_GardenFlags_BendLeft30 | companion | 4 x 2.8 x 0.27 | one-off | 3,109 | 5 | start of the bend on the kerb side (y = 0), z = 0 = walking surface; the path lies on the outside of the bend |
| ORRA-0102_GardenFlags_Court4x4 | companion | 4 x 4 x 0.27 | 4 x 4 x 0 | 8,319 | 1 | corner of the field, z = 0 = walking surface; the field lies at x 0 .. 4, y -4 .. 0 |
| ORRA-0102_GardenFlags_CourtFiller30 | companion | 4 x 1.07 x 0.22 | one-off | 1,526 | 5 | same origin as ORRA-0102_GardenFlags_BendLeft30; the piece lies outside the bend, between its outer edge and the line y = -2 |
| ORRA-0102_GardenFlags_CourtWedge30 | companion | 4 x 2 x 0.22 | one-off | 2,330 | 1 | tip of the wedge, z = 0 = walking surface; one side runs along +X, the other turned left by 30 degrees |
| ORRA-0107_MossyKerb_Straight4m | companion | 3.99 x 0.33 x 0.47 | 4 x 0 x 0 | 6,124 | 1 | start of the run at the path (y = 0), z = 0 = walking surface; the kerb lies at +Y |
| ORRA-0107_MossyKerb_BendLeft30 | companion | 2.97 x 0.99 x 0.46 | one-off | 4,840 | 5 | start of the bend at the path (y = 0), z = 0 = walking surface; the kerb lies on the inside of the bend |
| ORRA-0141_GardenRill_Straight4m | companion | 4.11 x 1.16 x 0.51 | 4 x 0 x 0 | 18,272 | 3 | same line as the path: start of the run, y = 0 = edge of the path, z = 0 = walking surface; the stream lies at y 0.20 .. 1.30 |
| ORRA-0141_GardenRill_BendLeft30 | companion | 2.9 x 1.75 x 0.45 | one-off | 14,556 | 10 | same line as the path: start of the bend, y = 0 = edge of the path, z = 0 = walking surface; the stream lies on the inside |
| ORRA-0141_GardenRill_Falls4m | companion | 4.03 x 1.13 x 0.75 | 4 x 0 x 0.32 | 29,571 | 9 | same line as the path: lower end of the run, y = 0 = edge of the path; z = 0 is the walking surface for a stream that starts level with it |
| ORRA-0141_GardenRill_Water4m | companion | 4 x 0.57 x 0.02 | 4 x 0 x 0 | 3,648 | 0 | same origin as ORRA-0141_GardenRill_Straight4m |
| ORRA-0141_GardenRill_WaterBend30 | companion | 2.87 x 1.26 x 0.02 | one-off | 2,848 | 0 | same origin as ORRA-0141_GardenRill_BendLeft30 |
| ORRA-0141_GardenRill_WaterFalls4m | companion | 4 x 0.57 x 0.33 | 4 x 0 x 0.32 | 5,120 | 0 | same origin as ORRA-0141_GardenRill_Falls4m |
| ORRA-0141_GardenRill_CulvertMouth | companion | 0.94 x 1.15 x 0.79 | one-off | 11,130 | 1 | same origin as the stream piece it closes: y = 0 = edge of the path; the piece lies at x -0.84 .. 0, its top at z = +0.36 |
| ORRA-0202_PlanterWall_Straight2m4 | companion | 2.41 x 0.38 x 0.72 | 2.4 x 0 x 0 | 30,600 | 1 | start of the wall on its front face (y = 0), z = 0 = path; the bed lies behind it at +Y (Unreal: -Y) |
| ORRA-0202_PlanterWall_Curve90 | companion | 1.61 x 1.61 x 0.72 | one-off | 31,232 | 5 | start of the wall on its front face, z = 0 = path; it turns left by 90 degrees with an outer radius of 1.6 m, the bed lies on the inside |
| ORRA-0202_PlanterBed_Soil2m4 | companion | 2.4 x 1.33 x 0.18 | 2.4 x 0 x 0 | 1,012 | 1 | same origin as ORRA-0202_PlanterWall_Straight2m4 |
| ORRA-0202_PlanterBed_SoilQuarter | companion | 1.33 x 1.33 x 0.19 | one-off | 718 | 1 | same origin as ORRA-0202_PlanterWall_Curve90 |
| ORRA-0166_FigTree_BroadLeavesOverPath | companion | 5.73 x 4.11 x 5.19 | one-off | 102,480 | 12 | centre of the trunk at ground level (z = 0); the trunk goes 0.35 m below ground; the long limb reaches 3.6 m towards +X, 2.3 to 2.9 m above the ground |
| ORRA-0197_WhiteClimber_HouseCorner | companion | 2.69 x 1.76 x 4.99 | one-off | 134,855 | 0 | corner of the house at ground level: the front wall is y = 0 (the plant covers x = -2.4 .. 0), the side wall is x = 0 (it reaches round to y = 1.3) |
| ORRA-0188_Rosemary_TallPaleBlue | companion | 1.23 x 1.28 x 1.38 | one-off | 62,304 | 0 | middle of the shrub at ground level |
| ORRA-0193_WhiteFlowers_Cushion | companion | 0.89 x 0.82 x 0.39 | one-off | 11,385 | 0 | middle of the cushion at ground level |
| ORRA-0171_GardenShrub_FreshGreen | companion | 1.91 x 2.08 x 1.65 | one-off | 24,990 | 0 | middle of the shrub at ground level |
| ORRA-0166_CitrusTree_ClayPot | companion | 1.06 x 1.07 x 1.86 | one-off | 18,443 | 2 | middle of the pot on the floor |
| ORRA-0215_GardenGate_HeavyRingLatch | companion | 1.38 x 0.17 x 2.15 | one-off | 19,828 | 1 | hinge axis at the ground, the leaf runs along +X, rails and ring towards -Y (Unreal: +Y) |
| ORRA-0215_GardenPier_RoughBlocks | companion | 0.73 x 0.74 x 2.83 | one-off | 35,232 | 1 | middle of the pier at ground level; the hinge pins stand on the +X side |
| ORRA-0271_GardenTable_EndBoards2m | companion | 2 x 0.92 x 0.76 | one-off | 25,976 | 5 | centre of the base at ground level |
| ORRA-0310_GardenChair_SlatBack | companion | 0.49 x 0.57 x 0.94 | one-off | 14,664 | 2 | on the floor under the middle of the seat; the sitter looks towards -Y (Unreal: +Y) |
| ORRA-0280_BracketClock_RoundEars | companion | 0.16 x 0.84 x 0.6 | one-off | 13,820 | 2 | on the wall or post at the height of the clock's axis; the bracket reaches to -Y (Unreal: +Y) |
| ORRA-0141_StreamBoulder_MossCap | companion | 1.11 x 0.82 x 0.79 | one-off | 6,720 | 2 | middle of the large stone at ground level |

### Notes per asset

* **ORRA-0216_GardenLoggia_GlazedBay**: Glazed bay: boarded panel below, clear panes, an arched head with ribbed glass.  One bay is 2.4 m; bays follow each other along X. Close the run with ORRA-0216_GardenLoggia_StartFrame and ORRA-0216_GardenLoggia_EndColumn. The room behind is ORRA-0216_GardenRoom_ClayBay4m8, one for two bays. The floor lies 0.45 m above the path.
* **ORRA-0216_GardenLoggia_DoorBay**: Bay with a double door, clear opening 1.84 x 2.36 m. Hang ORRA-0216_GardenLoggia_DoorLeaf on both hinges: on the left one as it is, on the right one turned by 180 degrees.  One bay is 2.4 m; bays follow each other along X. Close the run with ORRA-0216_GardenLoggia_StartFrame and ORRA-0216_GardenLoggia_EndColumn. The room behind is ORRA-0216_GardenRoom_ClayBay4m8, one for two bays. The floor lies 0.45 m above the path.
* **ORRA-0216_GardenLoggia_DoorLeaf**: Glazed door leaf for ORRA-0216_GardenLoggia_DoorBay, 0.91 x 2.33 m, brass knob and hinges. Both faces are alike.
* **ORRA-0216_GardenLoggia_StartFrame**: Closes the start of the loggia: stone end of the terrace, glazed quarter arch over an open passage 2.4 m wide. Place it at the origin of the first bay. Put ORRA-0216_GardenLoggia_Steps in front where people go down to the path.
* **ORRA-0216_GardenLoggia_EndColumn**: Closes the end of the loggia: last column, glazed quarter arch over an open passage, stone end of the terrace. Place it at x = 2.4 x number of bays.
* **ORRA-0216_GardenLoggia_Steps**: Three worn stone steps, 1.9 m wide, 0.45 m high (risers of 0.15 m, treads of 0.34 m), from the garden path to the loggia.
* **ORRA-0216_GardenRoom_ClayBay4m8**: Garden room behind two bays of the loggia, 4.8 m long and 3.4 m deep, 4.7 m high inside: board floor, cream wainscot, window and two lamps in the back wall, clay roof above the glass vault. Place it at the origin of the first of the two bays. Its ends are open; close them with ORRA-0216_GardenRoom_StartWall and ORRA-0216_GardenRoom_EndWall. The two lamps glow: put a warm point light of about 60 cm reach in each.
* **ORRA-0216_GardenRoom_EndWall**: Stone end wall of the garden room with a coped slope: plaster inside, coursed stone outside. The roof slopes one way only, so the start and the end of a run have their own walls.
* **ORRA-0216_GardenRoom_StartWall**: Stone end wall of the garden room with a coped slope: plaster inside, coursed stone outside. The roof slopes one way only, so the start and the end of a run have their own walls.
* **ORRA-0008_GardenHouse_StoneClayHip**: Closed shell, NOT enterable. Garden house, 12.4 x 7.8 m, eaves 6.5 m above its floor: walls laid block by block on the garden side (S) and the side towards the loggia (E), the other two carry the same stone as a texture; hipped clay roof, three chimneys. The upper garden side has no windows: ORRA-0038_ShutterRow_FourLouvred covers it at (0.95, 0, 3.62). ORRA-0239_LeanToPorch_ClayBraced stands at (0.35, 0, -0.18). About 175k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0038_ShutterRow_FourLouvred**: Four wide pairs of dark green louvred shutters in one frame, closed: 9.60 x 2.40 m, 0.17 m deep, lead on the head, five small brackets below. It covers a blank wall or a gallery opening of 9.4 x 2.2 m.
* **ORRA-0239_LeanToPorch_ClayBraced**: Lean-to porch on the garden side of the house: 8.4 m long, 2.6 m deep, four posts on stone pads with curved braces, open rafters, clay tiles. Clear height 2.5 m under the front beam. No floor of its own.
* **ORRA-0277_PorchWashLine_FiveCloths**: Wash line of 5.6 m with five undyed cloths, the biggest hangs 1.6 m down. No collision. Hang it under the porch or between two walls.
* **ORRA-0102_GardenFlags_Straight4m**: Garden path, 4 m long, 2 m wide. Flags in rows across the path, warm grey, worn smooth, 27 to 46 cm deep and 34 to 88 cm wide, none twice. Both ends are cut straight, so straight runs, bends and the court follow each other in any order.
* **ORRA-0102_GardenFlags_BendLeft30**: Garden path, left bend of 30 degrees; its inner edge has a radius of 6 m. Turned round it is a right bend. Flags in rows across the path, warm grey, worn smooth, 27 to 46 cm deep and 34 to 88 cm wide, none twice. Both ends are cut straight, so straight runs, bends and the court follow each other in any order.
* **ORRA-0102_GardenFlags_Court4x4**: Widened part of the garden path in front of the terrace, 4 x 4 m. Flags in rows across the path, warm grey, worn smooth, 27 to 46 cm deep and 34 to 88 cm wide, none twice. Both ends are cut straight, so straight runs, bends and the court follow each other in any order.
* **ORRA-0102_GardenFlags_CourtFiller30**: Fills the corner between the outer edge of the bend and a straight court: 4 m long, 0 to 1.07 m wide. Place it at the origin of the bend; ORRA-0102_GardenFlags_Court4x4 follows at (0, -2, 0).
* **ORRA-0102_GardenFlags_CourtWedge30**: Wedge of 30 degrees with sides of 4 m, between two courts that follow the path round the bend.
* **ORRA-0107_MossyKerb_Straight4m**: Straight, 4 m. Kerb of long rounded stones with moss, 0.20 m wide, 0.12 m above the path; the stones go 0.31 m down, so that they also line the stream beside them, even where its bed lies 0.2 m lower.
* **ORRA-0107_MossyKerb_BendLeft30**: Left bend of 30 degrees, inner line of the path 6 m in radius. Kerb of long rounded stones with moss, 0.20 m wide, 0.12 m above the path; the stones go 0.31 m down, so that they also line the stream beside them, even where its bed lies 0.2 m lower.
* **ORRA-0141_GardenRill_Straight4m**: Garden stream beside the kerb: 0.5 m of water over pebbles, stone lining towards the path, a bank of mossy stones towards the garden. Straight, 4 m. ORRA-0141_GardenRill_Water4m is its water, ORRA-0107_MossyKerb_Straight4m closes it towards the path.
* **ORRA-0141_GardenRill_BendLeft30**: Garden stream beside the kerb: 0.5 m of water over pebbles, stone lining towards the path, a bank of mossy stones towards the garden. Left bend of 30 degrees. ORRA-0141_GardenRill_WaterBend30 is its water.
* **ORRA-0141_GardenRill_Falls4m**: Garden stream beside the kerb: 0.5 m of water over pebbles, stone lining towards the path, a bank of mossy stones towards the garden. With two falls of 0.16 m over flat stones, at x = 1.30 and 3.40: the end stands 0.32 m higher than the start. Its lining reaches up to the kerb over the whole length, so set the higher end level with the path or up to 0.05 m below it. ORRA-0141_GardenRill_WaterFalls4m is its water.
* **ORRA-0141_GardenRill_Water4m**: Water of the straight garden stream, about 15 cm deep, with quick low waves. Repeats every 4 m; it runs towards the start, -X (move the normal map along -U, 0.6 m a second).
* **ORRA-0141_GardenRill_WaterBend30**: Water of the bend of the garden stream. Runs towards the start of the bend (move the normal map along -U).
* **ORRA-0141_GardenRill_WaterFalls4m**: Water of the run with the two falls of 0.16 m: smooth above, a broken sheet over the lip stones, white water in the pools. Runs towards the start (-X); U already follows the flow.
* **ORRA-0141_GardenRill_CulvertMouth**: End of the garden stream: under a lintel with an iron grate the water runs away below the paving. Place it at the lower end of ORRA-0141_GardenRill_Falls4m; its top is then level with the path when the higher end of the falls lies 0.04 m below the path.
* **ORRA-0202_PlanterWall_Straight2m4**: Low planter wall of rough stones, 2.4 m long, 0.34 m thick, about 0.46 m high above the path, 0.22 m below. ORRA-0202_PlanterBed_Soil2m4 fills the bed behind it.
* **ORRA-0202_PlanterWall_Curve90**: Round corner of the planter wall, outer radius 1.6 m, 90 degrees.
* **ORRA-0202_PlanterBed_Soil2m4**: Soil of the bed behind ORRA-0202_PlanterWall_Straight2m4: 1.33 m deep, surface 0.375 m above the path, so that the wall stands about 8 cm higher. Two beds back to back meet at y = 1.60.
* **ORRA-0202_PlanterBed_SoilQuarter**: Quarter round of soil for the bed inside ORRA-0202_PlanterWall_Curve90.
* **ORRA-0166_FigTree_BroadLeavesOverPath**: Old fig with a thick leaning trunk that forks at 2.0 m; the longest limb crosses a path. Broad five-lobed leaves of 20 to 34 cm, purple figs, smooth grey bark.
* **ORRA-0197_WhiteClimber_HouseCorner**: Climber with white flowers on an outer house corner, 5.3 m high: thirteen old stems that rise at the corner and fan out over both walls. No collision. It needs a real corner of 90 degrees behind it.
* **ORRA-0188_Rosemary_TallPaleBlue**: Tall rosemary in flower: 64 upright woody stems, dense needles, some 520 pale blue flowers. About 1.4 m wide and 1.2 m high. Set several 0.9 m apart for a hedge.
* **ORRA-0193_WhiteFlowers_Cushion**: Cushion of white garden flowers with narrow leaves, 0.6 m wide, 0.35 m high. For the edge of a stream or a path.
* **ORRA-0171_GardenShrub_FreshGreen**: Bright green garden shrub with many stems from the ground and oval leaves, 1.7 m high, 1.6 m wide.
* **ORRA-0166_CitrusTree_ClayPot**: Small citrus tree in a clay pot, 1.8 m high with a round crown and fifteen orange fruits.
* **ORRA-0215_GardenGate_HeavyRingLatch**: Heavy garden gate, 1.30 m wide, 2.16 m high, dark blue-green paint worn at the edges: two posts, three thick rails and two braces in front of seven boards, two strap hinges, slide latch and a ring. Turn it about its origin to open it. It hangs on ORRA-0215_GardenPier_RoughBlocks.
* **ORRA-0215_GardenPier_RoughBlocks**: Pier of rough stones, 0.62 m square and 2.5 m high with two flat top stones, 0.35 m below ground, with two iron pins for ORRA-0215_GardenGate_HeavyRingLatch. Put the origin of the gate at the connection point 'gate'.
* **ORRA-0271_GardenTable_EndBoards2m**: Garden table of silver-grey oak: long boards between two end boards with rounded corners, deep apron, square legs with stretchers. 2.00 x 0.92 m, 0.755 m high. Nails show in the end boards.
* **ORRA-0310_GardenChair_SlatBack**: Slat-back garden chair without arms, grey weathered oak like the table. 0.48 m wide, seat at 0.445 m, 0.92 m high.
* **ORRA-0280_BracketClock_RoundEars**: Two-faced brass clock, 0.48 m across, with two round leaves on the case, on a green iron bracket with scrolls. Twelve strokes, no figures; both faces show the same time, the hands are part of the piece. Hang it 2.6 m or more above the floor. The dial of twelve hours is an assumption.
* **ORRA-0141_StreamBoulder_MossCap**: Rounded boulder with moss, about 0.9 m across and 0.6 m high, with two small stones, for the bank of the garden stream.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFig_FigSkin | 0.8 | 1024 px | 0.3 x 0.19 x 0.27, everywhere |
| M_BM_BarkFig_OldBrown | 0.8 | 1024 px | 0.6 x 0.5 x 0.41, everywhere |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_FigLeaf | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoliageAtlas_CitrusSkin | 1.0 | 2048 px | 1.45 x 1.22 x 0.55, everywhere |
| M_BM_FoliageAtlas_LeafFresh | 1.0 | 2048 px | 0.8 x 1.02 x 0.72, everywhere |
| M_BM_FoliageAtlas_NeedleGreyGreen | 1.0 | 2048 px | 0.42 x 0.62 x 0.66, everywhere |
| M_BM_FoliageAtlas_PetalPaleBlue | 1.0 | 2048 px | 0.32 x 0.5 x 1.7, everywhere |
| M_BM_FoliageAtlas_PetalWhite | 1.0 | 2048 px | 1.24 x 1.27 x 1.55, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_OldMortar | 4.0 | 2048 px | 0.4 x 0.345 x 0.275, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_GateBlueGreen | 1.0 | 1024 px | 0.076 x 0.147 x 0.144, painted area only (ORM blue) |
| M_BM_PaintedTimber_TownTeal | 1.0 | 1024 px | 0.05 x 0.15 x 0.145, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RibbedGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RiverPebbles | 2.0 | 2048 px |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_TableSilver | 2.0 | 2048 px | 0.86 x 0.8 x 0.74, everywhere |
| M_BM_TownMasonry | 4.0 | 2048 px |  |
| M_BM_TownStone | 2.0 | 2048 px |  |
| M_BM_WashLinen | 0.4 | 1024 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WornSlab | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 26 passed clean, 17 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0216_GardenRoom_ClayBay4m8: pivot: origin is 2.521 m outside the bounds
* ORRA-0216_GardenRoom_EndWall: pivot: origin is 2.588 m outside the bounds
* ORRA-0216_GardenRoom_StartWall: pivot: origin is 2.587 m outside the bounds
* ORRA-0277_PorchWashLine_FiveCloths: texel_density: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies
* ORRA-0102_GardenFlags_CourtFiller30: pivot: origin is 0.928 m outside the bounds
* ORRA-0141_GardenRill_Straight4m: pivot: origin is 0.173 m outside the bounds
* ORRA-0141_GardenRill_BendLeft30: pivot: origin is 0.176 m outside the bounds
* ORRA-0141_GardenRill_Falls4m: pivot: origin is 0.171 m outside the bounds
* ORRA-0141_GardenRill_Water4m: pivot: origin is 0.260 m outside the bounds
* ORRA-0141_GardenRill_WaterBend30: pivot: origin is 0.260 m outside the bounds
* ORRA-0141_GardenRill_WaterFalls4m: pivot: origin is 0.260 m outside the bounds
* ORRA-0141_GardenRill_CulvertMouth: pivot: origin is 0.198 m outside the bounds
* ORRA-0202_PlanterBed_Soil2m4: pivot: origin is 0.270 m outside the bounds
* ORRA-0202_PlanterBed_SoilQuarter: pivot: origin is 0.270 m outside the bounds
* ORRA-0171_GardenShrub_FreshGreen: normals: 0 zero-length/non-finite, 2.52% of corners oppose their face
* ORRA-0166_CitrusTree_ClayPot: normals: 0 zero-length/non-finite, 1.07% of corners oppose their face
* ORRA-0215_GardenGate_HeavyRingLatch: pivot: origin is 0.029 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_RibbedGlass` is new: see section 2. `M_BM_PaneGlass` and `M_BM_WindowGlass` are the see-through panes of the earlier batches.
* `M_BM_LampGlow`: emissive, warm (about 2700 K).
* `M_BM_WaterSurface` and `M_BM_WaterfallSheet`: the water shader of the earlier water batches. The manifest names the textures and what the vertex colours mean. In the stream the water flows towards -X of each piece (vertex colour B = speed).
* `M_BM_FigLeaf` and all `M_BM_FoliageAtlas...` slots: shading model Two Sided Foliage. For `_NeedleGreyGreen`, `_PetalPaleBlue` and `_PetalWhite` use the base colour as subsurface colour: with a yellow one the blue flowers turn cream in the low sun.
* New tints, that is the plain material times a colour: `M_BM_BarkFig_FigSkin`, `_OldBrown`, `M_BM_FoliageAtlas_CitrusSkin`, `_LeafFresh`, `_NeedleGreyGreen`, `_PetalPaleBlue`, `_PetalWhite`, `M_BM_PaintedTimber_GateBlueGreen`, `M_BM_TimberWeathered_TableSilver`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## 5. The layout
`validation/scenes/garden/` holds the garden of the concept picture as a layout file with the positions of all 258 pieces (5,765,015 triangles); `previews/_assembly_garden_*.png` are its pictures. It replaces the garden of Batch_082. What still differs from the concept picture:

* The light in the concept picture is warmer: golden patches of sun through the leaves on the path, sun rays beside the gate. Here the path lies in flatter, greyer light.
* The paving in front of the house is wider and emptier; in the concept picture beds and climbers come closer to the path, and more of the bay can be seen.
* The fig leaves are darker and hang as a closer mass.
* The two people and the smoke over the roof are not part of the library.
* The house stands a little farther away and shows fewer chimneys; the lavender grows in larger mounds.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_garden_*.png` are Blender renders with stand-in water, haze and open ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 43 files, 26 without a remark, 17 with a notice, no failure. The notices: the origin of 14 pieces lies outside the body on purpose (up to 2.6 m: garden room, stream, soil and court filler are placed by the point of the path or loggia they belong to); on the shrub and the citrus tree 1 to 3 % of the leaf corners are shaded away from their face, so that the crown looks round; the rope of the wash line has 3.4 times finer texture than usual.
* **Direction of the faces:** 43 of 43 as meant.
* **Faces in the same plane:** none in the 43 files.
* **Looking in from outside:** 39 of 43 closed. The fig (5.4 % of the view rays) has single, two-sided leaves. On three stream beds (0.3 to 0.7 %) the outer edge of the earth bed is open towards the ground beside it: let the terrain cover it.
* **Wrong corners in flat faces:** none in the 49 faces that the tool could judge.
* **Grain across the wood:** the tool judged only 3 long boards in this batch; none has the grain across.
* **The layout:** 258 pieces with 324 collision bodies: no two pieces stand in each other except the 40 pairs where it is meant (the list `MEANT` in `scenes.py` names them). `tools/placement/ground_check.py` compared 150 plants and stones with the ground: none hangs free or is buried.

## Known weak points

* **The picture is still not the concept picture.** Section 5 says where it differs.
* The house is a closed shell. Its two back sides carry the stone as a texture, not as blocks.
* The garden room behind the glass is empty but for its lamps and window; it is made to be seen through the panes.
* Nobody has walked through the layout, and nobody has measured what it costs in the game. The fig (102,480 triangles), the climber and the rosemary have no lighter levels yet.
* The clock dial has twelve strokes; that Orra divides its day into twelve hours is an assumption.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.
