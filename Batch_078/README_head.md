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
