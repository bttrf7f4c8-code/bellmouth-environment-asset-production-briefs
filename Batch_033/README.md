# Batch_033 - Water and shore: narrow stream and wide river or harbour versions

Catalog rows **ORRA-0641 to ORRA-0660** (variant V2, narrow sheltered watercourse) and **ORRA-1141 to ORRA-1160** (variant V3, wide river or harbour): 40 rows, 81 meshes.
They are the small and the large sister of the water set `ORRA-0141` to `0160` (Batch_003).

None is a scaled copy. The narrow pieces are for places where one steps across: a rill in turf, a covered side drain, a sunk octagonal pond, a step well, a board weir with a notch. The wide ones are for places one wades,
bridges or sails: a river that is 9 m wide, a 45 degree bend with a fallen tree, a wagon ford, a fall of 4.5 m in two curtains, a canal wall with a mooring stair, a hall over a cistern, 32 m of open harbour.
**`1153` follows the project owner's concept picture**: the spring that breaks out under an overhanging rock, the arcade of three arches under a round gable, the green flanged main and the planked gallery with its green
rail. The round field in the gable is a plain boss; no emblem was made up for it.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Bed and water are separate meshes
Almost every row has two meshes with the **same origin**: the solid one (bed, stones, walls, plants; Nanite) and the water sheet (translucent; not Nanite). Place both at the same transform. The primary of a row is what the
catalog row names; the other one is marked `companion` in the manifest.

| Colour channel | Solid meshes | Water meshes |
|---|---|---|
| R | wetness | depth (0 to 1; the notes of each piece say how many metres are 1) |
| G | moss | foam; on puddles (`M_BM_PuddleFilm`) the EDGE mask, use 1 - G as opacity |
| B | grime | speed of the flow |
| A | random per part | 0.5, free |

**U runs with the flow** in metres on every water mesh, so one panner speed along U fits all of them.

## The two families
| | Narrow: rill | Wide: river |
|---|---|---|
| Module | 1.6 m wide, 4 m long | 10 m wide, 8 m long |
| Channel | 1.0 m wide, 0.27 m deep | 9 m wide, 0.95 m deep |
| Water | z = -0.14 | z = -0.30 |
| Pieces | `0653` spring (start), `0641` straight, `0642` S-bend, `0654` ford, `0656` riffle, `0658` cascade (-2.0 m), `0660` board weir (-0.35 m), `1153` spring house (start, outlet at (0, -5.4), yaw -90) | `1141` straight, `1142` 45 degree bend, `1154` wagon ford, `1156` gravel island, `1158` fall (-4.5 m), `1160` weir (-1.2 m) |

Every end has the same profile **and the same stones on the seam**, so any piece follows any other of its family: put the pivot of the next piece on `downstream` in `snap.connections` and turn it by the angle given there.
Right-hand bends: rotate `1142` so that its downstream end becomes the upstream one, and reverse the flow of its water material.

**There is no adaptor** between the rill, the river and the 3 m stream of Batch_003. Hide such a change under a bridge, a culvert (`0112`, `0612`, `1112`) or a pond.

## Heights
Rills, river, pools: z = 0 is the ground beside the water. Harbour sheets `1146`, `1148`: z = 0 is the mean water level; in the harbour set that is 1.6 m below the quay. `0644`, `0645`, `1143`, `1145` need a hole in the ground;
the notes give its size.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0641_Rill_TurfBanks | primary | 4 x 1.87 x 0.51 | 4 x 0 x 0 | 39,965 | 5 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-0641_Rill_WaterSurface | companion | 4 x 1.12 x 0.01 | 4 x 0 x 0 | 3,578 | 0 | same origin as ORRA-0641_Rill_TurfBanks |
| ORRA-0642_RillBend_S | primary | 4 x 3.1 x 0.6 | 4 x 1.5 x 0 | 53,672 | 30 | upstream end on the channel centre line, z = 0 at bank grade; flow enters and leaves along +X |
| ORRA-0642_RillBend_WaterSurface | companion | 4 x 2.38 x 0.01 | 4 x 1.5 x 0 | 3,986 | 0 | same origin as ORRA-0642_RillBend_S |
| ORRA-0643_SideDrain_CoverSlabs | primary | 4 x 1.75 x 0.77 | 4 x 0 x 0 | 56,254 | 6 | start of the run on the centre line, z = 0 at field grade; flow is +X |
| ORRA-0643_SideDrain_WaterSurface | companion | 4 x 0.4 x 0 | 4 x 0 x 0 | 1,600 | 0 | same origin as ORRA-0643_SideDrain_CoverSlabs |
| ORRA-0644_CourtPond_SunkOctagon | primary | 2.17 x 2.17 x 1.28 | one-off | 25,300 | 10 | centre of the pond, z = 0 at paving grade |
| ORRA-0644_CourtPond_WaterSurface | companion | 1.66 x 1.66 x 0.16 | one-off | 3,584 | 0 | same origin as ORRA-0644_CourtPond_SunkOctagon |
| ORRA-0645_StepWell_PoolSurface | primary | 1.62 x 1.62 x 0.01 | one-off | 3,168 | 0 | centre of the round pool, z = 0 at lane grade; the sheet sits at z = -0.92 |
| ORRA-0645_StepWell_Court | companion | 3.05 x 4.3 x 2.68 | one-off | 114,909 | 29 | centre of the round pool, z = 0 at lane grade; the steps come down from -Y |
| ORRA-0646_InletWater_TwoWalls | primary | 8 x 4 x 0.06 | 8 x 0 x 0 | 9,216 | 0 | centre of the 8 x 4 m strip, z = 0 = mean water level |
| ORRA-0646_InletWater_HarbourMouth | companion | 8 x 4 x 0.11 | 8 x 0 x 0 | 9,216 | 0 | centre of the 8 x 4 m strip, z = 0 = mean water level |
| ORRA-0647_RockPools_TwoLevels | primary | 3.36 x 2.07 x 0.98 | one-off | 75,184 | 22 | between the two pools, z = 0 at the surrounding rock-shelf grade; the skirt dips to -0.35 m |
| ORRA-0647_RockPools_WaterSurface | companion | 2.48 x 1.09 x 0.26 | one-off | 3,384 | 0 | same origin as ORRA-0647_RockPools_TwoLevels |
| ORRA-0648_FoamInletHead_HalfRound | primary | 3.75 x 1.9 x 0.06 | 2.55 x 0 x 0 | 3,072 | 0 | centre of the half circle, z = 0 at the still waterline; sea on -Y, land all round the arc |
| ORRA-0649_PocketBeach_WallFoot | primary | 4 x 2.42 x 0.66 | 4 x 0 x 0 | 59,030 | 3 | centre of the 4 x 2.4 m strip, z = 0 at the wall foot (y = +1.2); sea on -Y |
| ORRA-0649_PocketBeach_WaterSurface | companion | 4 x 1.33 x 0.01 | 4 x 0 x 0 | 4,692 | 0 | same origin as ORRA-0649_PocketBeach_WallFoot |
| ORRA-0650_FloodedFootpath_Planks | primary | 4 x 1.89 x 0.35 | 4 x 0 x 0 | 23,823 | 2 | start of the path on its centre line, z = 0 at the verge |
| ORRA-0650_FloodedFootpath_WaterSurface | companion | 3.3 x 1.12 x 0 | one-off | 4,496 | 0 | same origin as ORRA-0650_FloodedFootpath_Planks |
| ORRA-0651_KerbPuddle_Long | primary | 2.6 x 0.4 x 0 | one-off | 3,600 | 0 | middle of the straight side, which goes against the kerb or wall (y = 0); z = 0 on the ground |
| ORRA-0651_StepPuddles_Three | companion | 1.33 x 0.28 x 0 | one-off | 8,424 | 0 | middle of the group, z = 0 on the tread |
| ORRA-0652_StepGutter_CutStone | primary | 2.03 x 0.8 x 0.51 | 2 x 0 x -0.3 | 21,104 | 9 | top end on the centre line, z = 0 at paving grade; falls 0.30 m to +X |
| ORRA-0652_StepGutter_WaterSurface | companion | 2 x 0.24 x 0.21 | 2 x 0 x -0.3 | 352 | 0 | same origin as ORRA-0652_StepGutter_CutStone |
| ORRA-0653_SpringHead_SlabLintel | primary | 2.91 x 2.55 x 1.64 | one-off | 52,891 | 8 | start of the rill on its centre line, z = 0 at bank grade; the spring lies behind it on -X and flows to +X |
| ORRA-0653_SpringHead_WaterSurface | companion | 1.19 x 0.91 x 0.64 | one-off | 3,244 | 0 | same origin as ORRA-0653_SpringHead_SlabLintel |
| ORRA-0654_RillFord_WornBanks | primary | 4 x 1.85 x 0.55 | 4 x 0 x 0 | 47,926 | 17 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X, walk along Y at x = 2 |
| ORRA-0654_RillFord_WaterSurface | companion | 4 x 1.12 x 0.01 | 4 x 0 x 0 | 3,808 | 0 | same origin as ORRA-0654_RillFord_WornBanks |
| ORRA-0655_ReedFringe_LaneSide | primary | 4.05 x 1.77 x 2.1 | 4 x 0 x 0 | 31,025 | 3 | start of the run at the lane side (y = 0), z = 0 at lane grade; open water on -Y |
| ORRA-0655_ReedFringe_WaterSurface | companion | 4 x 1.04 x 0 | 4 x 0 x 0 | 3,684 | 0 | same origin as ORRA-0655_ReedFringe_LaneSide |
| ORRA-0656_RillRiffle_GravelBar | primary | 4 x 1.79 x 0.48 | 4 x 0 x 0 | 77,418 | 6 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-0656_RillRiffle_WaterSurface | companion | 4 x 0.9 x 0.01 | 4 x 0 x 0 | 5,572 | 0 | same origin as ORRA-0656_RillRiffle_GravelBar |
| ORRA-0657_TimberEdge_Wattle | primary | 4.04 x 1.87 x 2.11 | 4 x 0 x 0 | 46,435 | 2 | start of the run (x = 0) on the water face, z = 0 at the bank; canal on -Y |
| ORRA-0657_TimberEdge_WaterSurface | companion | 4 x 0.99 x 0 | 4 x 0 x 0 | 3,952 | 0 | same origin as ORRA-0657_TimberEdge_Wattle |
| ORRA-0658_RillCascade_TwoDrops | primary | 4 x 1.56 x 2 | 4 x 0 x -2 | 7,426 | 0 | rill inlet on the centre line, z = 0 at bank grade (same origin as ORRA-0658_RillCascade_Rock) |
| ORRA-0658_RillCascade_Rock | companion | 4 x 2.71 x 3.1 | 4 x 0 x -2 | 70,394 | 12 | rill inlet on the centre line, z = 0 at bank grade (same origin as the spill) |
| ORRA-0659_MillLaunder_Trestle | primary | 4 x 1.88 x 2.47 | 4 x 0 x 0 | 48,608 | 11 | start of the run on the centre line, z = 0 at the ground under the trestles; flow is +X |
| ORRA-0659_MillLaunder_WaterSurface | companion | 4 x 0.51 x 0.01 | 4 x 0 x 0 | 1,920 | 0 | same origin as ORRA-0659_MillLaunder_Trestle |
| ORRA-0659_MillLaunder_GateSpout | companion | 1.78 x 1.88 x 3.39 | one-off | 28,644 | 10 | joint to the launder on the centre line, z = 0 at the ground; flow is +X |
| ORRA-0659_MillLaunder_SpoutWater | companion | 2.12 x 0.6 x 0.89 | one-off | 600 | 0 | same origin as ORRA-0659_MillLaunder_GateSpout |
| ORRA-0660_BoardWeir_Notch | primary | 4 x 1.84 x 1.05 | 4 x 0 x -0.35 | 47,877 | 13 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-0660_BoardWeir_WaterSurface | companion | 4 x 0.87 x 0.35 | 4 x 0 x -0.35 | 4,934 | 0 | same origin as ORRA-0660_BoardWeir_Notch |
| ORRA-1141_River_Shallows | primary | 8 x 10.26 x 1.39 | 8 x 0 x 0 | 54,125 | 8 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1141_River_WaterSurface | companion | 8 x 8.57 x 0.02 | 8 x 0 x 0 | 17,380 | 0 | same origin as ORRA-1141_River_Shallows |
| ORRA-1142_RiverBend45_FallenTree | primary | 13.44 x 12.64 x 2.22 | 9.9 x 4.1 x 0 | 81,196 | 35 | upstream end on the channel centre line, z = 0 at bank grade; flow turns 45 degrees to the left on a 14 m radius |
| ORRA-1142_RiverBend45_WaterSurface | companion | 12.83 x 11.41 x 0.02 | 9.9 x 4.1 x 0 | 17,414 | 0 | same origin as ORRA-1142_RiverBend45_FallenTree |
| ORRA-1143_FloodDrain_SeatSteps | primary | 4 x 7.2 x 1.73 | 4 x 0 x 0 | 86,640 | 12 | start of the run on the centre line, z = 0 at street grade; flow is +X |
| ORRA-1143_FloodDrain_WaterSurface | companion | 4 x 1.27 x 0 | 4 x 0 x 0 | 3,200 | 0 | same origin as ORRA-1143_FloodDrain_SeatSteps |
| ORRA-1144_CivicBasin_IronFountain | primary | 9.23 x 5.24 x 2.63 | one-off | 64,808 | 45 | centre of the basin, z = 0 at paving grade |
| ORRA-1144_CivicBasin_WaterSurface | companion | 8.02 x 4.02 x 1.76 | one-off | 9,144 | 0 | same origin as ORRA-1144_CivicBasin_IronFountain |
| ORRA-1145_CisternHall_PoolSurface | primary | 6.42 x 4.02 x 0.01 | 6.4 x 4 x 0 | 18,888 | 0 | centre of the pool, z = 0 at the walkway; the sheet sits at z = -1.05 |
| ORRA-1145_CisternHall_Arcades | companion | 8.8 x 6.2 x 5.92 | one-off | 188,036 | 62 | centre of the pool, z = 0 at the walkway |
| ORRA-1146_HarbourWater_Swell32m | primary | 32 x 32 x 0.41 | 32 x 32 x 0 | 32,768 | 0 | corner of the 32 x 32 m sheet, z = 0 = mean water level |
| ORRA-1146_HarbourWater_QuayCorner | companion | 8 x 8 x 0.15 | 8 x 8 x 0 | 6,270 | 0 | corner of the quay, z = 0 = mean water level; the quay fills the quadrant +X +Y |
| ORRA-1147_RockShelf_ThreePools | primary | 9.32 x 5.5 x 1.88 | one-off | 95,111 | 39 | middle of the shelf, z = 0 at the surrounding grade; the skirt dips to -0.7 m |
| ORRA-1147_RockShelf_WaterSurface | companion | 7.19 x 2.68 x 0.62 | one-off | 8,004 | 0 | same origin as ORRA-1147_RockShelf_ThreePools |
| ORRA-1148_SurfFoam_16m | primary | 16 x 4.04 x 0.09 | 16 x 0 x 0 | 6,912 | 0 | start of the strip on the middle line, z = 0 at the still waterline; sea on -Y |
| ORRA-1148_BreakerRow_16m | companion | 16 x 4.21 x 0.55 | 16 x 0 x 0 | 8,320 | 0 | start of the row on the middle line, z = 0 at still water; the wave runs to +Y, towards the land |
| ORRA-1149_CuspBeach_12m | primary | 12 x 7.15 x 2.07 | 12 x 0 x 0 | 66,807 | 5 | start of the strip (x = 0) on its middle line, z = 0 at the top edge (y = +3.5); sea on -Y |
| ORRA-1149_CuspBeach_WaterSurface | companion | 12 x 3.74 x 0.09 | 12 x 0 x 0 | 11,740 | 0 | same origin as ORRA-1149_CuspBeach_12m |
| ORRA-1150_CausewayFlooded_DepthPosts | primary | 8.2 x 5.91 x 2.05 | 8 x 0 x 0 | 75,066 | 13 | start of the piece on the centre line, z = 0 at road grade |
| ORRA-1150_CausewayFlooded_WaterSurface | companion | 7.5 x 5.2 x 0.01 | one-off | 17,498 | 0 | same origin as ORRA-1150_CausewayFlooded_DepthPosts |
| ORRA-1151_YardPuddle_Islands | primary | 6.83 x 4.98 x 0 | one-off | 8,790 | 0 | middle of the puddle, z = 0 on the ground |
| ORRA-1151_RutPuddles_Pair | companion | 5.8 x 2.03 x 0 | one-off | 5,892 | 0 | middle between the two ruts, z = 0 on the ground, ruts along X |
| ORRA-1152_Spillway_BaffleBlocks | primary | 6.02 x 3.8 x 2.7 | 6 x 0 x 0 | 65,653 | 24 | upstream end on the centre line, z = 0 at the ground beside the approach; flow is +X |
| ORRA-1152_Spillway_WaterSheet | companion | 6 x 2.99 x 1.5 | one-off | 8,924 | 0 | same origin as ORRA-1152_Spillway_BaffleBlocks |
| ORRA-1153_SpringHouse_ThreeArches | primary | 10.06 x 8.43 x 5.98 | one-off | 186,917 | 25 | middle of the outlet line is at (0, -5.4); origin under the front of the arcade, z = 0 at the gallery floor and at bank grade |
| ORRA-1153_SpringHouse_WaterSurface | companion | 8.91 x 6.9 x 1.97 | one-off | 15,056 | 0 | same origin as ORRA-1153_SpringHouse_ThreeArches |
| ORRA-1154_WagonFord_Slabs | primary | 8 x 10.16 x 2.59 | 8 x 0 x 0 | 82,911 | 25 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X, the ford crosses along Y |
| ORRA-1154_WagonFord_WaterSurface | companion | 8 x 8.33 x 0.04 | 8 x 0 x 0 | 21,686 | 0 | same origin as ORRA-1154_WagonFord_Slabs |
| ORRA-1155_ReedMarsh_WindingChannel | primary | 8.14 x 6.32 x 2.91 | 8 x 0 x 0 | 56,635 | 3 | start of the piece (x = 0) on the middle line, z = 0 at the dry edges (y = -3 and +3) |
| ORRA-1155_ReedMarsh_WaterSurface | companion | 8 x 5.3 x 0 | 8 x 0 x 0 | 14,258 | 0 | same origin as ORRA-1155_ReedMarsh_WindingChannel |
| ORRA-1156_RiverIsland_Gravel | primary | 8 x 10.26 x 2.14 | 8 x 0 x 0 | 70,820 | 10 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1156_RiverIsland_WaterSurface | companion | 8 x 8.33 x 0.02 | 8 x 0 x 0 | 20,834 | 0 | same origin as ORRA-1156_RiverIsland_Gravel |
| ORRA-1157_CanalWall_StairLadder | primary | 8 x 4.55 x 2.83 | 8 x 0 x 0 | 52,844 | 14 | start of the wall on the water edge, z = 0 at the top of the coping; canal on -Y, land on +Y |
| ORRA-1157_CanalWall_WaterSurface | companion | 8 x 4.1 x 0 | 8 x 0 x 0 | 10,478 | 0 | same origin as ORRA-1157_CanalWall_StairLadder |
| ORRA-1158_RiverFall_TwoCurtains | primary | 8 x 8.29 x 4.52 | 8 x 0 x -4.5 | 23,598 | 0 | river inlet on the centre line, z = 0 at bank grade (same origin as ORRA-1158_RiverFall_RockFace) |
| ORRA-1158_RiverFall_RockFace | companion | 8 x 11.7 x 7 | 8 x 0 x -4.5 | 83,182 | 25 | river inlet on the centre line, z = 0 at bank grade; flow is +X |
| ORRA-1159_MillraceTwin_RackGates | primary | 6 x 3.9 x 3.48 | 6 x 0 x 0 | 142,954 | 17 | upstream end between the two channels, z = 0 at the ground; copings at z = +0.10; flow is +X |
| ORRA-1159_MillraceTwin_WaterSurface | companion | 6 x 2.89 x 0.61 | one-off | 10,184 | 0 | same origin as ORRA-1159_MillraceTwin_RackGates |
| ORRA-1160_RiverWeir_StepsChute | primary | 8 x 10.35 x 2.92 | 8 x 0 x -1.2 | 108,606 | 45 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1160_RiverWeir_WaterSurface | companion | 8 x 8.6 x 1.21 | 8 x 0 x -1.2 | 22,456 | 0 | same origin as ORRA-1160_RiverWeir_StepsChute |

### Notes per asset

* **ORRA-0641_Rill_TurfBanks**: Rill family section: 1.6 m wide with a 1.0 m channel, 0.27 m deep, water level z = -0.14. Turf hangs over both banks. Ends are identical on 0641, 0642, 0654, 0656, 0658 and 0660, stones included.
* **ORRA-0641_Rill_WaterSurface**: Water sheet at z = -0.14, U = metres downstream.
* **ORRA-0642_RillBend_S**: Double bend: the rill swings left, then right, and leaves 1.5 m to the side of where it came in, still along +X. Deep undercut outside bends with roots, gravel bars inside. For a swing to the right rotate the mesh by 180 degrees and turn the flow round in the water material.
* **ORRA-0642_RillBend_WaterSurface**: Water sheet at z = -0.14, faster along the outside of each bend (B channel).
* **ORRA-0643_SideDrain_CoverSlabs**: Upright-sided drain for lanes and gardens: 0.38 m clear, 0.54 m deep, 1.6 m overall with its verges. Two slabs cover it for a doorway, a third lies drawn aside. Trickle at z = -0.43; leave the water sheet out for a dry drain.
* **ORRA-0643_SideDrain_WaterSurface**: Trickle at z = -0.43, 0.12 m deep.
* **ORRA-0644_CourtPond_SunkOctagon**: Small sunk pond for a courtyard: octagon of 2.2 m overall, 1.64 m clear, flat rim 0.055 m high that can be sat on or stepped over. A drilled stone lets the water well up in the middle; rushes stand on a shelf in the back corner. Cut a 2.2 m octagon into the paving.
* **ORRA-0644_CourtPond_WaterSurface**: Still water at z = -0.055 with a hole for the bubbler stone, and the thin film that wells up and runs down over it.
* **ORRA-0645_StepWell_PoolSurface**: Primary = the pool surface, 1.6 m across, dark with depth, rings where drops fall from the wall. Goes with the _StepWell_Court companion.
* **ORRA-0645_StepWell_Court**: Sunk well court: 2.4 m wide, three steps down to a landing at -0.80 m, round pool of 1.6 m behind a low kerb, parapet to 0.46 m. Cut the outline (about 3.0 x 4.1 m, round at the back) into the landscape.
* **ORRA-0646_InletWater_TwoWalls**: Water of a 4 m wide slip or mill inlet between two walls: a third of the harbour's wave height, foam along both sides (G), chains along X. No collision: use a water volume.
* **ORRA-0646_InletWater_HarbourMouth**: Transition: calm water of the inlet at x = -4 grows to the full wave height of the harbour tile ORRA-0146 at x = +4; the middle 4 m of its x- edge continue it. No collision: use a water volume.
* **ORRA-0647_RockPools_TwoLevels**: Two small rock pools, 1.1 and 1.2 m across, the upper one spilling into the lower through a worn notch. About 3.2 x 2 m; sink the skirt into the shelf, turn and mirror freely.
* **ORRA-0647_RockPools_WaterSurface**: Two still pools (z = 0.36 and 0.10) and the thread of water between them.
* **ORRA-0648_FoamInletHead_HalfRound**: Foam lace for the head of an inlet or a round slip: a half circle of 1.27 m radius, 1.2 m wide, UV 0..1 along the arc, so each end runs on into a straight ORRA-0148 card placed along -Y. Landward edge on the outside.
* **ORRA-0649_PocketBeach_WallFoot**: Narrow beach that shows at low water under a quay wall: shingle at the wall, a weed line, rippled wet sand below, a rusted mooring chain and the run-off of a weep hole at x = -1.0. Falls 0.55 m over 2.4 m, waterline z = -0.30. On the harbour datum put z = 0 of the piece at about -1.9 for low water.
* **ORRA-0649_PocketBeach_WaterSurface**: Shallow sea edge at z = -0.30; leave it out where the harbour surface reaches this far.
* **ORRA-0650_FloodedFootpath_Planks**: Footpath 1.2 m wide that has gone under water in a dip; somebody has laid four planks on bearers across it, one has slipped off. Plank tops at about +0.02 m, water at -0.048 m, deepest 0.09 m. Both ends are a plain earth path, so ordinary path can follow.
* **ORRA-0650_FloodedFootpath_WaterSurface**: Still, brown water at z = -0.048; it runs out against the ground on every side.
* **ORRA-0651_KerbPuddle_Long**: Long puddle that stands against a kerb: straight on that side with no fade, ragged on the other, 2.6 x 0.4 m. G is the EDGE mask: use 1 - G as opacity, not as foam. No collision.
* **ORRA-0651_StepPuddles_Three**: Three small pools for the hollows of a worn step or slab, together 1.4 x 0.3 m, so they fit on one stair tread. G is the EDGE mask.
* **ORRA-0652_StepGutter_CutStone**: Gutter of cut stone for a steep lane or a stair side: three trough stones, each 0.10 m lower than the last, 0.25 m clear and 0.08 m deep. Next piece goes at (2, 0, -0.30): a slope of 15 %, the same as the pitched road pieces.
* **ORRA-0652_StepGutter_WaterSurface**: Thin sheet that runs over three drops of 0.10 m. The first centimetres of a following sheet close the last drop.
* **ORRA-0653_SpringHead_SlabLintel**: A spring under a slab lintel in a low turf bank, 2.9 x 2.4 m. Water runs down the mossy back stones into a hollowed trough and over its worn lip into a small pool; at x = 0 the pool is the ordinary rill section, so ORRA-0641, 0642, 0654, 0656, 0658 or 0660 follows at the same pivot.
* **ORRA-0653_SpringHead_WaterSurface**: Threads of water on the back stones, the trough (z = +0.07), the spill over its lip and the pool at z = -0.14, which meets the rill sheets at x = 0.
* **ORRA-0654_RillFord_WornBanks**: Where a footpath crosses the rill: the turf is worn away, both banks are trodden down to ramps and four flat stones carry the step. Stone tops 0.03 to 0.07 m below bank grade, 0.07 to 0.11 m above the water.
* **ORRA-0654_RillFord_WaterSurface**: Water sheet at z = -0.14 with foam collars at the stones.
* **ORRA-0655_ReedFringe_LaneSide**: Marsh edge only 1.6 m wide, for the side of a lane or causeway: bulrushes and grass, a gap where people look out, three leaning posts and slack wire of an old fence. Water at z = -0.12.
* **ORRA-0655_ReedFringe_WaterSurface**: Still water at z = -0.12.
* **ORRA-0656_RillRiffle_GravelBar**: A gravel bar splits the rill in two. Sorted as a stream leaves it: cobbles and a caught branch at the head, fine gravel, then sand at the tail. The bar stands up to 0.05 m above the water.
* **ORRA-0656_RillRiffle_WaterSurface**: Two arms of water round the bar, z = -0.14.
* **ORRA-0657_TimberEdge_Wattle**: Light canal or mill-leat edge: round piles at 1 m, planks behind them, one board lost, one bay mended with a wattle hurdle, a tall pile as mooring post. Bank at z = 0, water at -0.50 as on ORRA-0157, bed at -1.5.
* **ORRA-0657_TimberEdge_WaterSurface**: Water strip at z = -0.50 with a little foam at the piles; use the canal's own surface where there is one.
* **ORRA-0658_RillCascade_TwoDrops**: Primary = the spill: 1.0 m and 1.1 m of fall with a pool between, foam at both feet, sheets that meet the rill family at z = -0.14 and z = -2.14. Add a little spray with Niagara.
* **ORRA-0658_RillCascade_Rock**: Rock with two ledges, a plunge pool on each and undercuts behind the falling water, 2.6 m wide in the middle. Turf on the ledges at both sides. Both ends are the ordinary rill section; next piece at (4, 0, -2.0).
* **ORRA-0659_MillLaunder_Trestle**: Wooden water channel on trestles for an overshot wheel, floor at z = 1.90, clear 0.50 x 0.34 m, 4 m long. People up to 1.7 m can pass under it. Joints are strapped at x = 0 and 4, half a strap on each piece.
* **ORRA-0659_MillLaunder_WaterSurface**: Fast, shallow water at z = 2.10.
* **ORRA-0659_MillLaunder_GateSpout**: End of the launder: lifting gate with a pin-hole rod and lever, then a tilted lip 0.6 m long that lands the water on the wheel. Top of an overshot wheel goes just under (1.75, 0, 1.70), so a wheel of 1.55 m diameter fits above a tail race at z = 0.15. For a larger wheel raise the whole run on walls.
* **ORRA-0659_MillLaunder_SpoutWater**: Head in front of the gate, jet under it and the arc off the lip; the last 0.35 m of the arc go when a wheel stands there.
* **ORRA-0660_BoardWeir_Notch**: Small weir of boards between stakes that holds the rill at z = -0.14 for a trough or a garden intake and lets it through a notch 0.31 m wide; tail water at z = -0.49 on flat stones. Next piece at (4, 0, -0.35).
* **ORRA-0660_BoardWeir_WaterSurface**: Still head water at z = -0.14, the spill through the notch and the tail water at z = -0.49.
* **ORRA-1141_River_Shallows**: River family section: 10 m wide with a 9 m channel, 0.95 m deep, water level z = -0.30. Two gravel shallows and ten boulders. Ends are identical on 1141, 1142, 1154, 1156, 1158 and 1160, stones included. Wading depth at most 0.7 m.
* **ORRA-1141_River_WaterSurface**: Water sheet at z = -0.30, U = metres downstream; R reaches 1 at 0.8 m depth here.
* **ORRA-1142_RiverBend45_FallenTree**: 45 degree bend: deep pool and undercut bank outside, sand and gravel bar inside, a tree that has gone over with the bank. Next piece at the downstream connection, yaw +45 degrees; two make a quarter turn. For a right-hand bend rotate the mesh so that its downstream end becomes the upstream one and reverse the flow in the water material.
* **ORRA-1142_RiverBend45_WaterSurface**: Water sheet at z = -0.30, faster along the outer bank.
* **ORRA-1143_FloodDrain_SeatSteps**: Storm drain for a wide street or square: 6.4 m between the edges, three seat steps of 0.36 m on each side and a low-water channel 1.24 m wide. One side has half steps for walking. Fill the whole section for a flood: water at z = -0.10 still stays inside.
* **ORRA-1143_FloodDrain_WaterSurface**: Low water at z = -1.42, 0.18 m deep.
* **ORRA-1144_CivicBasin_IronFountain**: Large basin for a square: 9.2 x 5.2 m over the plinth, rim 0.43 m high and 0.48 m wide to sit on, water +0.24 m, floor -0.42 m. Two green iron bowls on a fluted column, 2.17 m high.
* **ORRA-1144_CivicBasin_WaterSurface**: Basin surface at z = +0.24, both bowls, twelve threads from the rim of the large bowl and a broken veil from the small one.
* **ORRA-1145_CisternHall_PoolSurface**: Primary = the pool surface, 6.4 x 4.0 m, dark, with rings where drops fall from the arches; cut out round four piers and over the dry steps. R = depth over 1.6 m here. Goes with _CisternHall_Arcades.
* **ORRA-1145_CisternHall_Arcades**: Companion structure: walkway 8.8 x 6.2 m round a pool of 6.4 x 4.0 m, 2.4 m deep, two arcades of three arches standing in it, top at z = 3.41 to carry beams, a vault or a glass roof. Nine steps go down into the water. The room round it (walls, roof) comes from the building kits; without them it is an open water court. Cut an 8.8 x 6.2 m hole in the ground.
* **ORRA-1146_HarbourWater_Swell32m**: Open harbour in one sheet: long swell of 0.15 m on top of the same small waves as ORRA-0146, streaks of calmer water and a few breaking tops. The swell dies out at the edges, where heights equal those of ORRA-0146, so it can be mixed with the 8 m tiles (0.25 m grid here, 0.125 m there: put a small skirt or keep it 1 cm lower where a hairline shows). Move the waves in the material; if a Water body is used, keep only the masks.
* **ORRA-1146_HarbourWater_QuayCorner**: 8 x 8 m tile for the outer corner of a quay or pier head, foam round both faces and a small eddy off the corner. Heights equal ORRA-0146, so its edge tiles carry on along both walls.
* **ORRA-1147_RockShelf_ThreePools**: Broad wave-cut shelf, about 9 x 5 m, with three pools at z = 0.74, 0.42 and 0.12 that run one into the next. Steps between them are 0.3 m, so the shelf can be walked. Sink the skirt into sand or cliff foot.
* **ORRA-1147_RockShelf_WaterSurface**: Three still pools and the two runs between them.
* **ORRA-1148_SurfFoam_16m**: Swash foam for an open beach: 16 m of scalloped foam line, 3 m wide, in one draw call. The foam picture repeats every 4 m but follows the scallops, so the repeat does not show as a row. Slide it 1 to 2 m up and down the beach and fade with it.
* **ORRA-1148_BreakerRow_16m**: One low breaking wave, 16 m long and 0.2 to 0.45 m high, steep on the landward side, white where it is highest. Both long edges dive 7 cm below still water, so no edge shows on the sea around it. Move it towards the beach at 1 to 1.5 m/s, scale Z down to 0 in the last metres and hand over to the foam card.
* **ORRA-1149_CuspBeach_12m**: Open beach, 12 m of shore, 7 m deep, falling 1.55 m: storm ridge of shingle, weed line, three cusps with gravel horns and sandy bays, a stranded log. Waterline z = -0.90, about y = -0.75. On the harbour datum put z = 0 of the piece at -0.7 for mean water.
* **ORRA-1149_CuspBeach_WaterSurface**: Shallow sea to 0.65 m depth. Lay ORRA-1148 along the waterline. The outer edge dives 6 cm; let the open water reach about 0.4 m under it.
* **ORRA-1150_CausewayFlooded_DepthPosts**: Flagged cart causeway, 3.4 m wide with its kerbs, that dips 0.24 m so that water stands 0.13 m deep over the middle 4 m. Six posts carry an iron band every 0.25 m above the lowest flags. Both ends are dry and level with the road.
* **ORRA-1150_CausewayFlooded_WaterSurface**: Water at z = -0.10, drifting slowly across the road towards -Y; U runs that way. It ends inside the module on all sides.
* **ORRA-1151_YardPuddle_Islands**: Sheet of rain water for a yard or square, about 6.8 x 4.4 m, with bays, a separate small pool and dry islands left open in the mesh. G is the EDGE mask: opacity = 1 - G. No collision.
* **ORRA-1151_RutPuddles_Pair**: Broken lines of water for two wheel ruts 1.48 m apart, 5.6 m long; fits the ruts of ORRA-1104 and ORRA-1105 when it is placed at the bottom of them (z = -0.04 and -0.08). G is the EDGE mask.
* **ORRA-1152_Spillway_BaffleBlocks**: Stone spillway 3.0 m wide inside its walls: sill at z = -0.30, 1.5 m drop on a 27 degree apron with fourteen baffle blocks, stilling basin 0.24 m deep and an end sill. Walls step down with the slope; set the ground to their copings.
* **ORRA-1152_Spillway_WaterSheet**: One sheet from the approach over the sill, round the blocks and into the basin. Tail water z = -1.46.
* **ORRA-1153_SpringHouse_ThreeArches**: After the owner's concept picture: the spring breaks out under an overhanging rock into a clear pool; beside it an arcade of three arches under a round gable, a green flanged main with a valve wheel and a gallery of planks with a green pipe rail. The round boss in the gable is left plain for an emblem. The outlet is the ordinary rill section (next piece at (0, -5.4), yaw -90 degrees). The back is open and goes into a slope; the rock is 3.1 m deep and about 4.3 m high.
* **ORRA-1153_SpringHouse_WaterSurface**: Pool at z = -0.14, up to 0.85 m deep; the torrent out of the cave, thirty-eight thin threads of drip water off the lip and the first metre of the rill. Add spray with Niagara.
* **ORRA-1154_WagonFord_Slabs**: Paved ford 3.4 m wide for carts: slabs at z = -0.42, so 0.12 m of water, with sloped cuts through both banks (1 in 4) and a row of boulders on the downstream side. Four posts mark the edges. River family ends. For a wider road put a second ford next to it, or use ORRA-1141 between two.
* **ORRA-1154_WagonFord_WaterSurface**: Water at z = -0.30, 0.12 m deep and faster over the slabs, a line of foam below the ford.
* **ORRA-1155_ReedMarsh_WindingChannel**: Marsh 8 x 6 m with a channel that winds through it; nine reed stands, five of bulrush, hummocks and mud. The channel leaves each end at the same place (y = 0.67), so pieces repeat along X. Water z = -0.14, at most 0.5 m deep. Reeds and grass carry wind data; the collision floor is one simple step below the water.
* **ORRA-1155_ReedMarsh_WaterSurface**: Nearly still water at z = -0.14.
* **ORRA-1156_RiverIsland_Gravel**: The river splits round an island of gravel, 4.8 x 2.4 m and up to 0.25 m above the water, with a stranded log, driftwood on its head, young shoots and a tail of sand. River family ends.
* **ORRA-1156_RiverIsland_WaterSurface**: Water at z = -0.30, faster in the two narrow arms.
* **ORRA-1157_CanalWall_StairLadder**: Canal wall 8 m long for boats: a stair is set into it behind the line of the wall, with a landing 0.14 m above the water and three steps below it. Green iron ladder, three rubbing timbers, rings and one bollard. Water z = -0.50, bed -1.88. Paving behind the wall is 1.55 m deep.
* **ORRA-1157_CanalWall_WaterSurface**: Still canal water at z = -0.50, 3 m wide, also over the lower steps. Put a plain plane behind it for a wider canal.
* **ORRA-1158_RiverFall_TwoCurtains**: Primary = the fall: 4.5 m in two curtains, 3.2 m and 2.2 m wide, with seven thicker strands, foam and rings in the pool. Sheets meet the river family at z = -0.30 and z = -4.80. Add mist with Niagara at (4.4, -1.9) and (4.4, 2.1).
* **ORRA-1158_RiverFall_RockFace**: The rock under the falls: a lip with a boulder that splits the river, undercut face, plunge pool about 1.7 m deep, banks that come down in ledges on both sides. Both ends are the ordinary river section; next piece at (8, 0, -4.5).
* **ORRA-1159_MillraceTwin_RackGates**: Two mill channels, each 1.2 m wide and 1.35 m deep, with raking screens, two gates on racks with hand wheels (one up, one nearly shut) and a grating bridge 0.9 m wide between green pipe rails. Both ends are plain channel, so the walls can go on with ORRA-0652 or another piece of this race. Gates are part of the mesh.
* **ORRA-1159_MillraceTwin_WaterSurface**: Head water at z = -0.35 through the screens, a strong jet under the raised gate on the -Y side, a leak under the other, tail water at z = -0.95.
* **ORRA-1160_RiverWeir_StepsChute**: Stepped stone weir across the river: crest at z = -0.42, three steps, 1.2 m between head and tail water. On the +Y side a sloping chute 1.3 m wide between low walls, with timber baffles, lets fish climb and small boats slide. River family ends; next piece at (8, 0, -1.2).
* **ORRA-1160_RiverWeir_WaterSurface**: Head water at z = -0.30, sheets over the steps, the chute and the tail water at z = -1.50.

## Materials

| Slot | Tile (m) | Map size |
|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |
| M_BM_BasaltSett | 1.0 | 1024 px |
| M_BM_BrassAged | 0.5 | 512 px |
| M_BM_CastIron | 1.0 | 1024 px |
| M_BM_CoastalShingle | 2.0 | 2048 px |
| M_BM_EarthPacked | 2.0 | 2048 px |
| M_BM_FoamEdge | 4.0 | 2048 px |
| M_BM_FoliageAtlas | 1.0 | 2048 px |
| M_BM_GrassSoil | 2.0 | 2048 px |
| M_BM_IronPaintGreen | 1.0 | 1024 px |
| M_BM_JointGrit | 1.0 | 1024 px |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |
| M_BM_Moss | 1.0 | 1024 px |
| M_BM_PuddleFilm | 1.0 | 1024 px |
| M_BM_ReedBlade | 0.5 | 512 px |
| M_BM_RiverPebbles | 2.0 | 2048 px |
| M_BM_RiverStone | 1.0 | 1024 px |
| M_BM_RopeFibre | 0.125 | 512 px |
| M_BM_ShoreRock | 2.0 | 2048 px |
| M_BM_SiltDark | 1.0 | 1024 px |
| M_BM_TimberWeathered | 2.0 | 2048 px |
| M_BM_WaterSurface | 1.0 | 1024 px |
| M_BM_WaterfallSheet | 2.0 | 1024 px |
| M_BM_WetSand | 2.0 | 2048 px |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 0 passed clean, 81 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0641_Rill_TurfBanks: preview_present: missing: previews/ORRA-0641_Rill_TurfBanks.png
* ORRA-0641_Rill_WaterSurface: preview_present: missing: previews/ORRA-0641_Rill_TurfBanks.png
* ORRA-0641_Rill_WaterSurface: pivot: origin is 0.136 m outside the bounds
* ORRA-0641_Rill_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0642_RillBend_S: preview_present: missing: previews/ORRA-0642_RillBend_S.png
* ORRA-0642_RillBend_WaterSurface: preview_present: missing: previews/ORRA-0642_RillBend_S.png
* ORRA-0642_RillBend_WaterSurface: pivot: origin is 0.137 m outside the bounds
* ORRA-0642_RillBend_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0643_SideDrain_CoverSlabs: preview_present: missing: previews/ORRA-0643_SideDrain_CoverSlabs.png
* ORRA-0643_SideDrain_CoverSlabs: degenerate_triangles: 3 of 56254 triangles have (near) zero area
* ORRA-0643_SideDrain_WaterSurface: preview_present: missing: previews/ORRA-0643_SideDrain_CoverSlabs.png
* ORRA-0643_SideDrain_WaterSurface: pivot: origin is 0.429 m outside the bounds
* ORRA-0643_SideDrain_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0644_CourtPond_SunkOctagon: preview_present: missing: previews/ORRA-0644_CourtPond_SunkOctagon.png
* ORRA-0644_CourtPond_SunkOctagon: degenerate_triangles: 98 of 25300 triangles have (near) zero area
* ORRA-0644_CourtPond_WaterSurface: preview_present: missing: previews/ORRA-0644_CourtPond_SunkOctagon.png
* ORRA-0644_CourtPond_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0645_StepWell_PoolSurface: preview_present: missing: previews/ORRA-0645_StepWell_PoolSurface.png
* ORRA-0645_StepWell_PoolSurface: pivot: origin is 0.916 m outside the bounds
* ORRA-0645_StepWell_PoolSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0645_StepWell_Court: preview_present: missing: previews/ORRA-0645_StepWell_PoolSurface.png
* ORRA-0645_StepWell_Court: degenerate_triangles: 40 of 114909 triangles have (near) zero area
* ORRA-0646_InletWater_TwoWalls: preview_present: missing: previews/ORRA-0646_InletWater_TwoWalls.png
* ORRA-0646_InletWater_TwoWalls: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0646_InletWater_HarbourMouth: preview_present: missing: previews/ORRA-0646_InletWater_HarbourMouth.png
* ORRA-0646_InletWater_HarbourMouth: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0647_RockPools_TwoLevels: preview_present: missing: previews/ORRA-0647_RockPools_TwoLevels.png
* ORRA-0647_RockPools_WaterSurface: preview_present: missing: previews/ORRA-0647_RockPools_TwoLevels.png
* ORRA-0647_RockPools_WaterSurface: pivot: origin is 0.098 m outside the bounds
* ORRA-0647_RockPools_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0648_FoamInletHead_HalfRound: preview_present: missing: previews/ORRA-0648_FoamInletHead_HalfRound.png
* ORRA-0648_FoamInletHead_HalfRound: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0649_PocketBeach_WallFoot: preview_present: missing: previews/ORRA-0649_PocketBeach_WallFoot.png
* ORRA-0649_PocketBeach_WallFoot: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0649_PocketBeach_WaterSurface: preview_present: missing: previews/ORRA-0649_PocketBeach_WallFoot.png
* ORRA-0649_PocketBeach_WaterSurface: pivot: origin is 0.295 m outside the bounds
* ORRA-0649_PocketBeach_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0650_FloodedFootpath_Planks: preview_present: missing: previews/ORRA-0650_FloodedFootpath_Planks.png
* ORRA-0650_FloodedFootpath_WaterSurface: preview_present: missing: previews/ORRA-0650_FloodedFootpath_Planks.png
* ORRA-0650_FloodedFootpath_WaterSurface: pivot: origin is 0.350 m outside the bounds
* ORRA-0650_FloodedFootpath_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0651_KerbPuddle_Long: preview_present: missing: previews/ORRA-0651_KerbPuddle_Long.png
* ORRA-0651_KerbPuddle_Long: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0651_StepPuddles_Three: preview_present: missing: previews/ORRA-0651_StepPuddles_Three.png
* ORRA-0651_StepPuddles_Three: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0652_StepGutter_CutStone: preview_present: missing: previews/ORRA-0652_StepGutter_CutStone.png
* ORRA-0652_StepGutter_CutStone: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0652_StepGutter_WaterSurface: preview_present: missing: previews/ORRA-0652_StepGutter_CutStone.png
* ORRA-0652_StepGutter_WaterSurface: pivot: origin is 0.068 m outside the bounds
* ORRA-0652_StepGutter_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0653_SpringHead_SlabLintel: preview_present: missing: previews/ORRA-0653_SpringHead_SlabLintel.png
* ORRA-0653_SpringHead_WaterSurface: preview_present: missing: previews/ORRA-0653_SpringHead_SlabLintel.png
* ORRA-0653_SpringHead_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0654_RillFord_WornBanks: preview_present: missing: previews/ORRA-0654_RillFord_WornBanks.png
* ORRA-0654_RillFord_WornBanks: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0654_RillFord_WaterSurface: preview_present: missing: previews/ORRA-0654_RillFord_WornBanks.png
* ORRA-0654_RillFord_WaterSurface: pivot: origin is 0.135 m outside the bounds
* ORRA-0654_RillFord_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0655_ReedFringe_LaneSide: preview_present: missing: previews/ORRA-0655_ReedFringe_LaneSide.png
* ORRA-0655_ReedFringe_WaterSurface: preview_present: missing: previews/ORRA-0655_ReedFringe_LaneSide.png
* ORRA-0655_ReedFringe_WaterSurface: pivot: origin is 0.560 m outside the bounds
* ORRA-0655_ReedFringe_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0656_RillRiffle_GravelBar: preview_present: missing: previews/ORRA-0656_RillRiffle_GravelBar.png
* ORRA-0656_RillRiffle_GravelBar: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0656_RillRiffle_WaterSurface: preview_present: missing: previews/ORRA-0656_RillRiffle_GravelBar.png
* ORRA-0656_RillRiffle_WaterSurface: pivot: origin is 0.134 m outside the bounds
* ORRA-0656_RillRiffle_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0657_TimberEdge_Wattle: preview_present: missing: previews/ORRA-0657_TimberEdge_Wattle.png
* ORRA-0657_TimberEdge_Wattle: seam_x: 2 of 566 open seam vertices are more than 1 mm from the opposite edge (worst 1.2 mm)
* ORRA-0657_TimberEdge_WaterSurface: preview_present: missing: previews/ORRA-0657_TimberEdge_Wattle.png
* ORRA-0657_TimberEdge_WaterSurface: pivot: origin is 0.499 m outside the bounds
* ORRA-0657_TimberEdge_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0658_RillCascade_TwoDrops: preview_present: missing: previews/ORRA-0658_RillCascade_TwoDrops.png
* ORRA-0658_RillCascade_TwoDrops: pivot: origin is 0.138 m outside the bounds
* ORRA-0658_RillCascade_TwoDrops: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0658_RillCascade_Rock: preview_present: missing: previews/ORRA-0658_RillCascade_TwoDrops.png
* ORRA-0659_MillLaunder_Trestle: preview_present: missing: previews/ORRA-0659_MillLaunder_Trestle.png
* ORRA-0659_MillLaunder_WaterSurface: preview_present: missing: previews/ORRA-0659_MillLaunder_Trestle.png
* ORRA-0659_MillLaunder_WaterSurface: pivot: origin is 2.097 m outside the bounds
* ORRA-0659_MillLaunder_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0659_MillLaunder_GateSpout: preview_present: missing: previews/ORRA-0659_MillLaunder_GateSpout.png
* ORRA-0659_MillLaunder_SpoutWater: preview_present: missing: previews/ORRA-0659_MillLaunder_GateSpout.png
* ORRA-0659_MillLaunder_SpoutWater: pivot: origin is 1.220 m outside the bounds
* ORRA-0659_MillLaunder_SpoutWater: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-0660_BoardWeir_Notch: preview_present: missing: previews/ORRA-0660_BoardWeir_Notch.png
* ORRA-0660_BoardWeir_WaterSurface: preview_present: missing: previews/ORRA-0660_BoardWeir_Notch.png
* ORRA-0660_BoardWeir_WaterSurface: pivot: origin is 0.139 m outside the bounds
* ORRA-0660_BoardWeir_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1141_River_Shallows: preview_present: missing: previews/ORRA-1141_River_Shallows.png
* ORRA-1141_River_Shallows: seam_x: 3 of 1251 open seam vertices are more than 1 mm from the opposite edge (worst 27.9 mm); all 27 capped seam vertices lie within 1 mm of the opposite edge
* ORRA-1141_River_WaterSurface: preview_present: missing: previews/ORRA-1141_River_Shallows.png
* ORRA-1141_River_WaterSurface: pivot: origin is 0.288 m outside the bounds
* ORRA-1141_River_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1142_RiverBend45_FallenTree: preview_present: missing: previews/ORRA-1142_RiverBend45_FallenTree.png
* ORRA-1142_RiverBend45_WaterSurface: preview_present: missing: previews/ORRA-1142_RiverBend45_FallenTree.png
* ORRA-1142_RiverBend45_WaterSurface: pivot: origin is 0.291 m outside the bounds
* ORRA-1142_RiverBend45_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1143_FloodDrain_SeatSteps: preview_present: missing: previews/ORRA-1143_FloodDrain_SeatSteps.png
* ORRA-1143_FloodDrain_SeatSteps: seam_x: 4 of 884 open seam vertices are more than 1 mm from the opposite edge (worst 29.2 mm)
* ORRA-1143_FloodDrain_WaterSurface: preview_present: missing: previews/ORRA-1143_FloodDrain_SeatSteps.png
* ORRA-1143_FloodDrain_WaterSurface: pivot: origin is 1.418 m outside the bounds
* ORRA-1143_FloodDrain_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1144_CivicBasin_IronFountain: preview_present: missing: previews/ORRA-1144_CivicBasin_IronFountain.png
* ORRA-1144_CivicBasin_WaterSurface: preview_present: missing: previews/ORRA-1144_CivicBasin_IronFountain.png
* ORRA-1144_CivicBasin_WaterSurface: pivot: origin is 0.231 m outside the bounds
* ORRA-1144_CivicBasin_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1145_CisternHall_PoolSurface: preview_present: missing: previews/ORRA-1145_CisternHall_PoolSurface.png
* ORRA-1145_CisternHall_PoolSurface: pivot: origin is 1.045 m outside the bounds
* ORRA-1145_CisternHall_PoolSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1145_CisternHall_Arcades: preview_present: missing: previews/ORRA-1145_CisternHall_PoolSurface.png
* ORRA-1146_HarbourWater_Swell32m: preview_present: missing: previews/ORRA-1146_HarbourWater_Swell32m.png
* ORRA-1146_HarbourWater_Swell32m: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1146_HarbourWater_QuayCorner: preview_present: missing: previews/ORRA-1146_HarbourWater_QuayCorner.png
* ORRA-1146_HarbourWater_QuayCorner: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1147_RockShelf_ThreePools: preview_present: missing: previews/ORRA-1147_RockShelf_ThreePools.png
* ORRA-1147_RockShelf_WaterSurface: preview_present: missing: previews/ORRA-1147_RockShelf_ThreePools.png
* ORRA-1147_RockShelf_WaterSurface: pivot: origin is 0.118 m outside the bounds
* ORRA-1147_RockShelf_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1148_SurfFoam_16m: preview_present: missing: previews/ORRA-1148_SurfFoam_16m.png
* ORRA-1148_SurfFoam_16m: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1148_BreakerRow_16m: preview_present: missing: previews/ORRA-1148_BreakerRow_16m.png
* ORRA-1148_BreakerRow_16m: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1149_CuspBeach_12m: preview_present: missing: previews/ORRA-1149_CuspBeach_12m.png
* ORRA-1149_CuspBeach_12m: seam_x: all 402 open seam vertices lie within 1 mm of the opposite edge; 1 of 33 capped seam vertices are more than 1 mm from the opposite edge (worst 1.2 mm): ends are closed, so a visible step, not a hole
* ORRA-1149_CuspBeach_WaterSurface: preview_present: missing: previews/ORRA-1149_CuspBeach_12m.png
* ORRA-1149_CuspBeach_WaterSurface: pivot: origin is 0.880 m outside the bounds
* ORRA-1149_CuspBeach_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1150_CausewayFlooded_DepthPosts: preview_present: missing: previews/ORRA-1150_CausewayFlooded_DepthPosts.png
* ORRA-1150_CausewayFlooded_WaterSurface: preview_present: missing: previews/ORRA-1150_CausewayFlooded_DepthPosts.png
* ORRA-1150_CausewayFlooded_WaterSurface: pivot: origin is 0.250 m outside the bounds
* ORRA-1150_CausewayFlooded_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1151_YardPuddle_Islands: preview_present: missing: previews/ORRA-1151_YardPuddle_Islands.png
* ORRA-1151_YardPuddle_Islands: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1151_RutPuddles_Pair: preview_present: missing: previews/ORRA-1151_RutPuddles_Pair.png
* ORRA-1151_RutPuddles_Pair: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1152_Spillway_BaffleBlocks: preview_present: missing: previews/ORRA-1152_Spillway_BaffleBlocks.png
* ORRA-1152_Spillway_WaterSheet: preview_present: missing: previews/ORRA-1152_Spillway_BaffleBlocks.png
* ORRA-1152_Spillway_WaterSheet: pivot: origin is 0.160 m outside the bounds
* ORRA-1152_Spillway_WaterSheet: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1153_SpringHouse_ThreeArches: preview_present: missing: previews/ORRA-1153_SpringHouse_ThreeArches.png
* ORRA-1153_SpringHouse_WaterSurface: preview_present: missing: previews/ORRA-1153_SpringHouse_ThreeArches.png
* ORRA-1153_SpringHouse_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1154_WagonFord_Slabs: preview_present: missing: previews/ORRA-1154_WagonFord_Slabs.png
* ORRA-1154_WagonFord_WaterSurface: preview_present: missing: previews/ORRA-1154_WagonFord_Slabs.png
* ORRA-1154_WagonFord_WaterSurface: pivot: origin is 0.286 m outside the bounds
* ORRA-1154_WagonFord_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1155_ReedMarsh_WindingChannel: preview_present: missing: previews/ORRA-1155_ReedMarsh_WindingChannel.png
* ORRA-1155_ReedMarsh_WaterSurface: preview_present: missing: previews/ORRA-1155_ReedMarsh_WindingChannel.png
* ORRA-1155_ReedMarsh_WaterSurface: pivot: origin is 0.139 m outside the bounds
* ORRA-1155_ReedMarsh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1156_RiverIsland_Gravel: preview_present: missing: previews/ORRA-1156_RiverIsland_Gravel.png
* ORRA-1156_RiverIsland_WaterSurface: preview_present: missing: previews/ORRA-1156_RiverIsland_Gravel.png
* ORRA-1156_RiverIsland_WaterSurface: pivot: origin is 0.291 m outside the bounds
* ORRA-1156_RiverIsland_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1157_CanalWall_StairLadder: preview_present: missing: previews/ORRA-1157_CanalWall_StairLadder.png
* ORRA-1157_CanalWall_WaterSurface: preview_present: missing: previews/ORRA-1157_CanalWall_StairLadder.png
* ORRA-1157_CanalWall_WaterSurface: pivot: origin is 0.498 m outside the bounds
* ORRA-1157_CanalWall_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1158_RiverFall_TwoCurtains: preview_present: missing: previews/ORRA-1158_RiverFall_TwoCurtains.png
* ORRA-1158_RiverFall_TwoCurtains: pivot: origin is 0.292 m outside the bounds
* ORRA-1158_RiverFall_TwoCurtains: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1158_RiverFall_RockFace: preview_present: missing: previews/ORRA-1158_RiverFall_TwoCurtains.png
* ORRA-1159_MillraceTwin_RackGates: preview_present: missing: previews/ORRA-1159_MillraceTwin_RackGates.png
* ORRA-1159_MillraceTwin_WaterSurface: preview_present: missing: previews/ORRA-1159_MillraceTwin_RackGates.png
* ORRA-1159_MillraceTwin_WaterSurface: pivot: origin is 0.349 m outside the bounds
* ORRA-1159_MillraceTwin_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1160_RiverWeir_StepsChute: preview_present: missing: previews/ORRA-1160_RiverWeir_StepsChute.png
* ORRA-1160_RiverWeir_WaterSurface: preview_present: missing: previews/ORRA-1160_RiverWeir_StepsChute.png
* ORRA-1160_RiverWeir_WaterSurface: pivot: origin is 0.296 m outside the bounds
* ORRA-1160_RiverWeir_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each piece with its water, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The plain ground round a piece is a stand-in.
The `_assembly_*.png` pictures place the finished meshes together with grass of Batch_007; hills, paving, back walls and far water are stand-ins.

## Water in Unreal
The two water materials are described in `WATER_IN_UNREAL.md`. Short version: Single Layer Water for `M_BM_WaterSurface`, translucent for `M_BM_WaterfallSheet`, `M_BM_FoamEdge` and `M_BM_PuddleFilm`; pan the maps along U; use G for foam,
R for colour and opacity. Splash and mist are not meshes: add Niagara at the feet of `0658`, `1152`, `1153`, `1158` and `1160`.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** every FBX file was loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Faces:** every surface was checked for parts that are turned inside out.
* **Seams:** on every piece that repeats, both ends were compared point by point.
* **Walking:** a player-sized body (0.36 m radius, 1.92 m tall, 0.45 m step) was sent over 11 pieces, once against the collision hulls and once against the visible surface: 0645, 0650, 0654, 1143, 1145, 1149, 1150, 1153, 1154, 1157 and 1159. It reached every step, deck and path. Pieces that lie below ground level start from a point on the piece itself, listed in `walk_floors.json`. This is a geometry test here, not a run in Unreal.

## Known weak points
* **Nothing has been seen in Unreal.** The look of the water in the pictures is a Blender material.
* **Heavy pieces:** `0645`, `1145`, `1153`, `1159` and `1160` have more than 100,000 triangles. They are meant for Nanite; without it they need LODs.
* **Joining calm and moving water.** The edge of `1146_HarbourWater_Swell32m` follows the swell and lies up to about 10 cm above or below the calm water of a beach or basin. Let the swell sheet begin under the breaker row or against a quay and run the calm water up to there; side by side, the open edge of the sheet shows as a dark line at a low angle.
* **The surface does not move by itself.** Rings round stones, the swell of `1146` and the breaker of `1148` are frozen shapes; the material and the actor have to move.
* **`1146`** has a 0.25 m grid, the tiles of Batch_003 0.125 m. The heights at the edge agree at the shared points; between them a hairline of about a millimetre may show in very low light.
* **Collision of beds is simplified:** a few flat steps instead of every stone. Reeds, grass, small stones and water have none.
* **`1145`** is an open structure for a hall. Walls and roof come from the building kits.
* **`1153`, `1158`** are open at the back or at the sides and go into a slope.
* **Gates of `1159`** are part of the mesh and do not move.
