# Batch_078 - The gorge

28 meshes for the gorge of the concept picture with the long pipe bridge: **crag walls** on both banks, **white water**, **hillsides** with a level path and a ledge for the water main, **fallen rock**, and the **main itself** round the hillside. The bridge is the one of Batch_073.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to: `1121` (cliffs), `1130` (hillsides), `1123` and `1125` (fallen rock), `1141` (river), `1117` (pipe bridge), `1247` to `1249` (water main).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept picture was used for look and proportion; it is not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**. In Unreal the rock lies towards **-Y** of the origin, the river in front of it towards +Y.

## 1. One origin for a bank
A wall and the hillside behind it have the **same origin and the same yaw**: the start of the foot line, z = 0 at the bank of the river. So a bank is a row of pairs.

| Distance from the foot line | Height | What is there |
|---|---|---|
| 0 | 0 (rock goes down to -3.0) | foot of the crag; the river of Batch_033 has its edge here |
| 0 to 8 m | 14 to 15.0 | crag with two turf ledges |
| 8 to 20.8 m | 15.0 to 16.2 | rocky meadow |
| 20.8 to 23.1 m | 16.20 | ledge for the main; axis of the pipe at 22.35 m, height 17.10 |
| 24.0 to 27.2 m | 17.56 | path, level, the same height as the boards of the bridge |
| to 32 m | 22.4 | slope above the path; from here on your terrain |

All joints are alike: any wall fits any wall, any hillside fits any hillside.

| Piece | Length | Use |
|---|---|---|
| `Gorge_Wall16m_Buttress`, `_Pillar`, `_Cleft` | 16 m | straight crag, three different faces |
| `Gorge_WallBend45_Inner` | 7.07 m | spur on the inner bank of the 45 degree bend; next piece +45 degrees (Unreal -45) |
| `Gorge_WallBend45_Outer` | 14.92 m | hollow crag on the outer bank; next piece -45 degrees (Unreal +45) |
| `Gorge_WallEnd_Left`, `_Right` | 13 m | the crag runs out into the hillside |
| `Gorge_Hillside16m_Meadow`, `_Outcrops` | 16 m | behind the straight crags |
| `Gorge_HillsideBend45_Outer` | bend | behind the hollow crag |
| `Gorge_HillsideSpur_Left`, `_Right` | 16 m, one end cut | behind the last crag before the spur and the first one after it |

The river falls. The foot of the rock reaches 3 m down, so the river may drop up to 2.5 m along one level row of crags.

## 2. White water (`1141`)
`Gorge_Rapids8m_Run` (falls 0.45 m) and `Gorge_Rapids8m_BlockBar` (falls 0.75 m) belong into a row of the 10 m river of Batch_033. Put the next piece at (8, 0, -0.45) or (8, 0, -0.75). The `_Water` piece has the same origin as its bed.

## 3. The bridge and the main
1. `PipeBridge_Long_Tower` of Batch_073 stands with its gorge edge 19 m behind the foot line, on `Gorge_BridgeLanding`; the far tower on `Gorge_BridgeLanding_FarBank`. The span of 48 m fits a river of 10 m with a crag on each bank.
2. `MainPipe_Elbow90` of Batch_023 on the point `pipe land` of the tower. It turns the main into the ledge.
3. From there `Gorge_MainPipe_Straight8m`, with a `Gorge_MainPipe_IronStand` at 0.7, 3.0, 4.75 and 7.3 m of each length.
4. Round the spur: `Gorge_MainPipe_Bend45` with `Gorge_MainPipe_ThrustBlock` in its middle, one straight length on each side.
5. Along the hollow bank: four times `Gorge_MainPipe_Curve11_R41`.
6. `Gorge_MainPipe_AirValve` clamps on anywhere on plain barrel, best at a high point.

## 4. Fallen rock
`Gorge_FallenBlock_Single`, `_Split`, `Gorge_FallenBlocks_Heap` and `Gorge_ScreeFan9m` cover the foot of the crags and break the straight line of the bank. Sink them 0.3 to 0.8 m.

`validation/scenes/gorge/placements.csv` holds a complete stretch with every piece in place, in Unreal values.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1121_Gorge_Wall16m_Buttress | companion | 16 x 9.67 x 17.98 | 16 x 0 x 0 | 247,778 | 18 | start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y), the river in front of it |
| ORRA-1121_Gorge_Wall16m_Pillar | companion | 16 x 10.34 x 17.98 | 16 x 0 x 0 | 256,080 | 18 | start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y), the river in front of it |
| ORRA-1121_Gorge_Wall16m_Cleft | companion | 16 x 9.56 x 17.98 | 16 x 0 x 0 | 263,852 | 18 | start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y), the river in front of it |
| ORRA-1121_Gorge_WallBend45_Inner | companion | 6.75 x 8.84 x 17.98 | one-off | 107,206 | 9 | start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y), the river in front of it |
| ORRA-1121_Gorge_WallBend45_Outer | companion | 19.09 x 13.95 x 17.98 | one-off | 234,844 | 18 | start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y), the river in front of it |
| ORRA-1121_Gorge_WallEnd_Right | companion | 12.42 x 9 x 17.98 | one-off | 163,472 | 12 | start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y) |
| ORRA-1121_Gorge_WallEnd_Left | companion | 12.68 x 8.77 x 17.98 | one-off | 159,596 | 12 | end of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y) |
| ORRA-1141_Gorge_Rapids8m_Run | companion | 8 x 10.31 x 1.91 | 8 x 0 x -0.45 | 77,165 | 61 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1141_Gorge_Rapids8m_Run_Water | companion | 8 x 8.38 x 0.6 | 8 x 0 x -0.45 | 33,112 | 0 | same origin as ORRA-1141_Gorge_Rapids8m_Run |
| ORRA-1141_Gorge_Rapids8m_BlockBar | companion | 8 x 10.19 x 2.72 | 8 x 0 x -0.75 | 78,227 | 61 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1141_Gorge_Rapids8m_BlockBar_Water | companion | 8 x 8.56 x 0.97 | 8 x 0 x -0.75 | 32,670 | 0 | same origin as ORRA-1141_Gorge_Rapids8m_BlockBar |
| ORRA-1130_Gorge_Hillside16m_Meadow | companion | 16 x 24.2 x 10.37 | 16 x 0 x 0 | 200,090 | 28 | the same as the wall in front of it: start of the foot line of the crag, z = 0 at bank grade of the river; the hillside lies at y = 8 to 32 |
| ORRA-1130_Gorge_Hillside16m_Outcrops | companion | 16 x 24.2 x 11.28 | 16 x 0 x 0 | 201,188 | 28 | the same as the wall in front of it: start of the foot line of the crag, z = 0 at bank grade of the river; the hillside lies at y = 8 to 32 |
| ORRA-1130_Gorge_HillsideBend45_Outer | companion | 36.06 x 32.05 x 11.01 | one-off | 271,097 | 42 | the same as the wall in front of it: start of the foot line of the crag, z = 0 at bank grade of the river; the hillside lies at y = 8 to 32 |
| ORRA-1130_Gorge_HillsideSpur_Right | companion | 16.5 x 24.2 x 11 | one-off | 167,500 | 23 | the same as the wall in front of it: start of the foot line of the crag, z = 0 at bank grade of the river; the hillside lies at y = 8 to 32 |
| ORRA-1130_Gorge_HillsideSpur_Left | companion | 16.5 x 24.2 x 10.19 | one-off | 164,281 | 23 | the same as the wall in front of it: start of the foot line of the crag, z = 0 at bank grade of the river; the hillside lies at y = 8 to 32 |
| ORRA-1123_Gorge_FallenBlock_Single | companion | 4.83 x 4 x 3.27 | one-off | 35,576 | 1 | middle of the piece at ground level; sunk by about a quarter, so it also fits uneven ground |
| ORRA-1123_Gorge_FallenBlock_Split | companion | 5 x 4.95 x 3.19 | one-off | 61,176 | 3 | middle of the piece at ground level; sunk by about a quarter, so it also fits uneven ground |
| ORRA-1123_Gorge_FallenBlocks_Heap | companion | 7.7 x 6.34 x 3.85 | one-off | 99,882 | 6 | middle of the piece at ground level; sunk by about a quarter, so it also fits uneven ground |
| ORRA-1125_Gorge_ScreeFan9m | companion | 10.31 x 5.81 x 3.91 | one-off | 171,713 | 9 | middle of the fan on the foot line of the crag, z = 0 at grade; the fan spreads towards -y (Unreal: +Y), its back lies inside the wall |
| ORRA-1117_Gorge_BridgeLanding | companion | 3.41 x 2.62 x 1.62 | one-off | 86,580 | 1 | the same as the hillside piece it stands in: on the foot line of the crag; x = 0 is the middle of the bridge |
| ORRA-1117_Gorge_BridgeLanding_FarBank | companion | 3.41 x 2.62 x 1.62 | one-off | 85,644 | 1 | the same as the hillside piece it stands in: on the foot line of the crag; x = 0 is the middle of the bridge |
| ORRA-1247_Gorge_MainPipe_Straight8m | companion | 8 x 1.04 x 1.04 | 8 x 0 x 0 | 19,016 | 4 | centre of the start flange face; the main runs along +X; axis 0.90 m above the ledge |
| ORRA-1247_Gorge_MainPipe_IronStand | companion | 0.46 x 1.78 x 1.66 | one-off | 7,928 | 5 | on the axis of the main, which runs along X; the ledge lies at z = -0.90 |
| ORRA-1248_Gorge_MainPipe_Curve11_R41 | companion | 8.17 x 1.82 x 1.04 | one-off | 8,080 | 6 | centre of the start flange face, travel along +X; axis 0.90 m above the ledge |
| ORRA-1248_Gorge_MainPipe_Bend45 | companion | 4.58 x 2.63 x 1.04 | one-off | 13,232 | 4 | centre of the start flange face, travel along +X; axis 0.90 m above the ledge |
| ORRA-1248_Gorge_MainPipe_ThrustBlock | companion | 2.25 x 1.8 x 1.73 | one-off | 38,312 | 2 | on the axis of the main at the middle of the bend, tangent along X; the bend turns to the left (+Y), the block stands outside; the ledge lies at z = -0.90 |
| ORRA-1249_Gorge_MainPipe_AirValve | companion | 0.44 x 0.97 x 1.57 | one-off | 8,136 | 5 | on the axis of the main, which runs along X; the ledge lies at z = -0.90 |

### Notes per asset

* **ORRA-1121_Gorge_Wall16m_Buttress**: Straight crag, 16 m, with two buttresses and two turf ledges. The foot reaches 3 m below bank grade, so the river in front of it may fall up to 2.5 m along the piece. Not climbable; the ledges are out of reach.
* **ORRA-1121_Gorge_Wall16m_Pillar**: Straight crag, 16 m: one broad pillar up to the lip and a slanting chimney beside it. Same joints as all other wall pieces.
* **ORRA-1121_Gorge_Wall16m_Cleft**: Straight crag, 16 m, split by a cleft 3 m deep in which boulders have jammed. A place for a trickle of water, a rope or a nest.
* **ORRA-1121_Gorge_WallBend45_Inner**: Spur on the inner bank of the 45 degree river bend; foot line 7.07 m long on a radius of 9 m. The next wall stands at the end point, turned by +45 degrees (Unreal: -45). Behind it the two neighbouring slopes run into each other; let them overlap.
* **ORRA-1121_Gorge_WallBend45_Outer**: Hollow crag on the outer bank of the 45 degree river bend; foot line 14.9 m long on a radius of 19 m. The next wall stands at the end point, turned by -45 degrees (Unreal: +45).
* **ORRA-1121_Gorge_WallEnd_Right**: Closes a row of walls on its right side as seen from the river: the face swings back and the lip comes down over 12 m. Terrain has to close the open hillside behind it.
* **ORRA-1121_Gorge_WallEnd_Left**: Closes a row of walls on its left side as seen from the river: the face swings back and the lip comes down over 12 m. Terrain has to close the open hillside behind it.
* **ORRA-1141_Gorge_Rapids8m_Run**: White-water section of the 10 m river family, 8 m long: the river falls 0.45 m in three short steps between broken limestone blocks. Ends are the family section; the next piece stands at (8, 0, -0.45).
* **ORRA-1141_Gorge_Rapids8m_Run_Water**: Falling water sheet with foam in the vertex colour (G) at the steps and round the blocks. Meets the river family at z = -0.30 and z = -0.75.
* **ORRA-1141_Gorge_Rapids8m_BlockBar**: White-water section of the 10 m river family, 8 m long: a bar of jammed blocks across the river, below it a pool; the river falls 0.75 m. The next piece stands at (8, 0, -0.75). Blocks stand 0.3 to 0.8 m out of the water; not a planned crossing.
* **ORRA-1141_Gorge_Rapids8m_BlockBar_Water**: Water over the bar of blocks and the pool below it. Meets the river family at z = -0.30 and z = -1.05. Spray belongs into Niagara at x = 3.5.
* **ORRA-1130_Gorge_Hillside16m_Meadow**: Hillside behind a straight crag, 16 m: rocky meadow, ledge for the town main, path 3.2 m wide, back slope. The path is level and can be walked from end to end.
* **ORRA-1130_Gorge_Hillside16m_Outcrops**: Second straight hillside, 16 m, with other rocks and outcrops; the same joints as all hillside pieces.
* **ORRA-1130_Gorge_HillsideBend45_Outer**: Hillside behind the hollow crag on the outer bank of the 45 degree bend: ledge and path follow the curve (path radius 44.6 m).
* **ORRA-1130_Gorge_HillsideSpur_Right**: Hillside behind the first straight crag after the spur on the inner bank. Its start is cut along the bisector of the bend, so it meets its counterpart; the path makes a bend of 45 degrees there.
* **ORRA-1130_Gorge_HillsideSpur_Left**: Hillside behind the last straight crag before the spur on the inner bank: counterpart of the other cut piece. Origin = END of that wall; the hillside runs towards -x.
* **ORRA-1123_Gorge_FallenBlock_Single**: Single block the size of a cart that broke out of the crag. Good cover; 2 m high, not climbable without help.
* **ORRA-1123_Gorge_FallenBlock_Split**: Block that split in two when it landed; the gap is too narrow for the player.
* **ORRA-1123_Gorge_FallenBlocks_Heap**: Heap of six blocks at the foot of a crag, 8 x 6 m. Put it with its back against a wall or beside the rapids, half in the water.
* **ORRA-1125_Gorge_ScreeFan9m**: Broken stone below a cleft, 9 m wide and 3.6 m high. Stands with its origin on the foot line of a wall piece; 38 degrees steep.
* **ORRA-1117_Gorge_BridgeLanding**: Fills the pipe ledge between the land side of PipeBridge_Long_Tower (Batch_073) and the path, 3.3 m wide. The main leaves the tower on the +x side, where the block is narrower.
* **ORRA-1117_Gorge_BridgeLanding_FarBank**: Fills the pipe ledge between the land side of PipeBridge_Long_TowerFarBank (Batch_073) and the path, 3.3 m wide. The main leaves the tower on the -x side, where the block is narrower.
* **ORRA-1247_Gorge_MainPipe_Straight8m**: Long length of the town main for open ground, with riveted seams and a sleeve joint in the middle. Same flanges as MainPipe_Straight3m. Two of them cover a hillside piece of 16 m.
* **ORRA-1247_Gorge_MainPipe_IronStand**: Iron stand that grips the main. The stone feet reach 0.34 m below the ledge, so it also stands on uneven ground. One every 2.7 m, not on a seam or flange: at 0.7, 3.0, 4.75 and 7.3 m of an 8 m length.
* **ORRA-1248_Gorge_MainPipe_Curve11_R41**: Length of the main that follows the hollow bank: 11.25 degrees to the right on a radius of 41.35 m, 8.12 m long. Four of them cover Gorge_HillsideBend45_Outer. Turned over (roll 180) it curves to the left.
* **ORRA-1248_Gorge_MainPipe_Bend45**: Bend of 45 degrees round the spur on the inner bank, radius 5.98 m, built of short rings. With one 8 m length on each side it covers the two cut hillside pieces exactly. Give it a Gorge_MainPipe_ThrustBlock.
* **ORRA-1248_Gorge_MainPipe_ThrustBlock**: Thrust block of masonry with two iron straps for the middle of Gorge_MainPipe_Bend45. It has the same curve as the bend.
* **ORRA-1249_Gorge_MainPipe_AirValve**: Air valve on a clamp, with four copper tubes looped over the main like those on the long bridge. One at every high point; it covers 0.42 m of plain barrel, away from seams, flanges and stands.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GrassSoil | 2.0 | 2048 px |  |
| M_BM_GrassSoil_Dry | 2.0 | 2048 px | 1.62 x 1.42 x 1.18, everywhere |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Sun | 2.0 | 2048 px | 1.12 x 1.09 x 1.03, everywhere |
| M_BM_RiverPebbles | 2.0 | 2048 px |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 18 passed clean, 10 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1141_Gorge_Rapids8m_Run_Water: pivot: origin is 0.230 m outside the bounds
* ORRA-1141_Gorge_Rapids8m_BlockBar_Water: pivot: origin is 0.217 m outside the bounds
* ORRA-1130_Gorge_Hillside16m_Meadow: pivot: origin is 12.200 m outside the bounds
* ORRA-1130_Gorge_Hillside16m_Outcrops: pivot: origin is 12.200 m outside the bounds
* ORRA-1130_Gorge_HillsideBend45_Outer: pivot: origin is 12.200 m outside the bounds
* ORRA-1130_Gorge_HillsideSpur_Right: pivot: origin is 12.200 m outside the bounds
* ORRA-1130_Gorge_HillsideSpur_Left: pivot: origin is 12.200 m outside the bounds
* ORRA-1125_Gorge_ScreeFan9m: degenerate_triangles: 14 of 171713 triangles have (near) zero area
* ORRA-1117_Gorge_BridgeLanding: pivot: origin is 21.400 m outside the bounds
* ORRA-1117_Gorge_BridgeLanding_FarBank: pivot: origin is 21.398 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_WaterSurface` is a **water shader**, as in Batch_033. The vertex colour carries depth (R), foam (G) and speed (B); the manifest names the three helper maps. Foam appears where the foam map is brighter than 1 - G; let it drift along +U. A light milky tint where G is above 0 makes it look like moving water instead of paint.
* `M_BM_FoliageAtlas` (grass tufts, ferns) is **opaque and two-sided**: the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* `M_BM_IronPaintGreen_MainPipe` is the shared green iron with the tint of the town main, see `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The two rapids are shown together with their water, under the name of the `_Water` piece. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_gorge_*.png` pictures show the pieces with the bridge of Batch_073, the river of Batch_033, elbows of Batch_023 and trees and shrubs of Batches 030, 031, 052 and 053. The hills behind are far hills of Batch_076 and single trees that stand on stand-in ground. That ground, the still water, the haze and the sky are **not** part of the delivery; the rows with the group `backdrop` in `placements.csv` belong to it and hang in the air without it.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 28 files, no failure, 10 with a notice: on nine hillside, landing and water pieces the origin lies up to 12.2 m outside the body, on purpose, because they share the foot line of the crag or the river axis; the scree fan has 14 triangles without area out of 171 713.
* **Direction of the faces:** 28 of 28 pieces face outward. The check found three pipe pieces with a few rings turned inside out; they were rebuilt.
* **Faces in the same plane:** none. 102 cm2 on the undersides of the two landing blocks were corrected.
* **Looking in from outside:** 26 of 28 closed. On the two rapids 0.9 % of the view rays meet the back of a pebble at the open ends of the bed; the other river pieces of Batch_033 have about the same value (0.7 to 1.2 %).
* **Joints:** the layout of the gorge has 42 joints, the widest gap is 0.00 mm at the connection points. The main leaves the elbow of the long bridge in the axis of the ledge and ends exactly at the hollow bank.
* **Relief at the joints:** the rock surfaces of two pieces that meet agree within 0.8 mm for 95 % of the points; the largest difference is 7.7 mm.
* **Overlaps:** no two pieces stand in each other by accident.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches 5 of 5 places: landing, middle of the bridge, far landing, path on the south bank and path in front of the spur. This is a geometry test with the collision bodies, not an Unreal test.

## Known weak points

* The pieces are heavy: walls about 250 000 triangles, hillsides 160 000 to 270 000. They are meant for Nanite. There are no light versions yet.
* The backs and the cut ends of walls and hillsides are flat, without relief. They belong against ground, another piece or a thicket.
* The back edges of the bends do not follow the neighbour exactly. That line lies behind the slope and cannot be seen from the path or the river.
* The rapids are open below at both ends, like all river pieces of Batch_033. The next river piece covers this; a free end needs a boulder or a weir.
* The foam is a still pattern. It needs a water material that moves it (see above).
* The two landing blocks, the spur and the fallen blocks are my additions. They are not in the concept picture; they are there so that the bridge, the path and the main can meet.
* The river needs the pieces of Batch_033 upstream and downstream, and the bridge is in Batch_073.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the stretch of the gorge and renders its pictures; it needs the whole repository.
