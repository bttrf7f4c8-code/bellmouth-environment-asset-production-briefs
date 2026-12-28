# Batch_051 - Water and shore: high water, low water and overgrown versions

Catalog rows **ORRA-1641 to 1660** (variant V4, wet high-water edge), **ORRA-2141 to 2160** (V5, exposed low water and sediment) and **ORRA-2641 to 2660** (V6, vegetation and erosion): 60 rows, 119 meshes.
They are three states of the first water set `ORRA-0141` to `0160` (Batch_003): the same stream, ditch, pond, cistern, quay edge, canal, fall, millrace and weir after days of rain, at the end of a dry spell, and after years without care.

They are not the old meshes with another water level. The banks, bars, walls and plants are modelled for the state they show: a flood leaves its drift line and a scour hole behind the boulder; low water shows the footing, the piles and four older water lines;
the overgrown bend has lost its bank under the roots of an alder stool. **What stayed the same on purpose is the joint**: every piece that has a joint fits its counterpart in Batch_003, so a stretch of river can change its state from one module to the next.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Bed and water are separate meshes
Almost every row has two meshes with the **same origin**: the solid one (bed, stones, walls, plants; Nanite) and the water sheet (translucent; not Nanite). Place both at the same transform. The mesh the catalog row names is the primary one; the other is marked `companion` in the manifest.

| Colour channel | Solid meshes | Water meshes |
|---|---|---|
| R | wetness | depth (0 to 1; the notes of each piece say how many metres are 1) |
| G | moss | foam; on puddles (`M_BM_PuddleFilm`) and at the harbour tiles the EDGE mask, for puddles use 1 - G as opacity |
| B | grime | speed of the flow |
| A | random per part | 0.5, free |

**U runs with the flow** in metres on every water mesh, so one panner speed along U fits all of them.

## Rows and water levels
z = 0 is the ground beside the water (harbour tiles: the still water itself). Metres, Blender Z = Unreal Z.

| | First set | High water | Low water | Overgrown |
|---|---|---|---|---|
| Stream, 4 m | `0141` -0.18 | `1641` -0.05 | `2141` -0.37 | `2641` -0.18 |
| Bend 45 deg | `0142` -0.18 | `1642` -0.05 | `2142` -0.37 | `2642` -0.18 |
| Pitched ditch | `0143` -0.64 | `1643` -0.14 | `2143` puddles, -0.655 | `2643` -0.64 |
| Garden pond | `0144` +0.22 | `1644` +0.345, spills | `2144` drained, puddle -0.262 | `2644` +0.22 |
| Village cistern | `0145` -0.35 | `1645` -0.06 | `2145` -1.38 | `2645` -0.62 |
| Harbour edge, 8 m | `0146` 0 | `1646` 0, swell | `2146` 0, mud apron | `2646` 0, weed |
| Tide pool | `0147` +0.05 | `1647` +0.13, awash | `2147` -0.22 | `2647` +0.05 |
| Foam line | `0148` | `1648` thick wrack foam | `2148` dried lace | `2648` weed line |
| Shore sand | `0149` -0.30 | `1649` -0.10 | `2149` -0.50, still pools | `2649` -0.30, dune foot |
| Flooded path | `0150` -0.045 | `1650` -0.03, plank walk | `2150` -0.105, mud cracks | `2650` -0.045 |
| Puddle | `0151` | `1651` four pools joined | `2151` drying, with mud patch | `2651` with turf ring |
| Stepped chute, -0.8 m | `0152` -0.09 | `1652` 0.00 | `2152` -0.125 | `2652` -0.09 |
| Spring niche | `0153` -0.06 | `1653` -0.045 | `2153` -0.24 | `2653` -0.06 |
| Ford | `0154` -0.18 | `1654` -0.05, tall blocks | `2154` -0.37, gravel ramp | `2654` -0.18, boulders |
| Reed marsh | `0155` -0.16 | `1655` -0.02 | `2155` -0.40 | `2655` -0.16 |
| Gravel bed, 4 x 4 m | `0156` | `1656` +0.12 | `2156` +0.01 | `2656` +0.035 |
| Canal edge | `0157` -0.50 | `1657` -0.12, spill sill | `2157` -1.35 | `2657` -0.50, slipped wall |
| Waterfall | `0158` -0.18 to -3.70 | `1658` -0.05 to -3.70 | `2158` -0.37 to -3.95 | `2658` -0.18 to -3.70 |
| Millrace | `0159` -0.20 / -0.62 | `1659` -0.08 / -0.45 | `2159` -0.26, dry | `2659` -0.47 / -0.62 |
| Weir | `0160` -0.18 / -1.12 | `1660` -0.05 / -0.75 | `2160` -0.36 / -1.27 | `2660` -0.265 / -1.12 |

## How to join them
* **Solid pieces:** any version fits any other at the ends given in `snap.connections`: stream, bend and ford with each other, and ditch, chute, canal, millrace, weir, path, sand, marsh and gravel bed each with its own family. Measured: 96 joints. At 70 of them 95 % of the edge points lie within 10 mm of the neighbour. The other 26 are loose beds of stones, gravel, silt or mud that do not meet as a line; the largest single differences there are 107 to 115 mm on the gravel beds (1656, 2156, 2656), 104 mm at the breach of 2660, 92 mm in the silt of 2143, 81 mm at the mud edge of 2146, 71 mm at the spillway of 1659, 11 to 64 mm in the runoff chutes and 50 mm at the silt of 2157. Cover those with a few loose stones or plants.
* **Water sheets only join at the same level.** For the stream there are two transition sheets: `1641_StreamHigh_StepDownSheet` goes on the last high-water piece (-0.05 down to -0.18), `2141_StreamLow_StepDownSheet` on the first low-water piece (-0.18 down to -0.37).
  For the others change the level at a weir, a gate or a culvert, or use one water plane at a single height.
* **The millrace** changes its level inside the piece: head before the gate, tail behind it.
* **Harbour tiles** `1646`, `2146`, `2646` keep the wave heights of `0146` on their open edges. The tide is not in the tiles: move the whole harbour plane.
* **Stand-alone pieces:** pond, cistern, tide pool and spring. They replace their counterparts at the same pivot; tide pools have an outline of their own.
* **Ground under the pieces:** cut the landscape as for Batch_003. The low-water pieces are not deeper than the first set, except the fall pool (z = -4.3) and the cistern (-1.72).

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1641_StreamHigh_DrownedBanks | primary | 4 x 3.22 x 0.92 | 4 x 0 x 0 | 51,433 | 30 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1641_StreamHigh_WaterSurface | companion | 4 x 2.85 x 0.02 | 4 x 0 x 0 | 8,968 | 0 | same origin as ORRA-1641_StreamHigh_DrownedBanks |
| ORRA-1641_StreamHigh_StepDownSheet | companion | 4 x 2.8 x 0.15 | 4 x 0 x 0 | 8,182 | 0 | same origin as ORRA-1641_StreamHigh_DrownedBanks |
| ORRA-1642_BendHigh_Overbank | primary | 5.3 x 4.36 x 0.92 | one-off | 58,508 | 30 | upstream end on the centre line, z = 0 at bank grade; flow enters along +X and leaves turned 45 degrees left (+Y) |
| ORRA-1642_BendHigh_WaterSurface | companion | 5.23 x 4.15 x 0.02 | one-off | 10,708 | 0 | same origin as ORRA-1642_BendHigh_Overbank |
| ORRA-1643_DitchHigh_BrimFull | primary | 4.09 x 2.34 x 1.18 | 4 x 0 x 0 | 64,106 | 3 | start of the run on the centre line, z = 0 at field grade; flow is +X |
| ORRA-1643_DitchHigh_WaterSurface | companion | 4 x 1.82 x 0.02 | 4 x 0 x 0 | 7,552 | 0 | same origin as ORRA-1643_DitchHigh_BrimFull |
| ORRA-1644_PondHigh_OverflowLip | primary | 4.47 x 4.47 x 1.13 | one-off | 113,078 | 31 | centre of the basin, z = 0 at paving grade |
| ORRA-1644_PondHigh_WaterSurface | companion | 4.4 x 4.4 x 0.59 | one-off | 17,692 | 0 | same origin as ORRA-1644_PondHigh_OverflowLip |
| ORRA-1645_CisternHigh_PoolSurface | primary | 5.83 x 2.59 x 0.25 | one-off | 8,752 | 0 | same origin as ORRA-1645_CisternHigh_Basin |
| ORRA-1645_CisternHigh_Basin | companion | 6.2 x 3.4 x 3.16 | one-off | 166,296 | 18 | centre of the cistern, z = 0 at yard grade |
| ORRA-1646_HarborHigh_WallSurge | primary | 8 x 8 x 0.78 | 8 x 8 x 0 | 21,504 | 0 | centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height) |
| ORRA-1646_HarborHigh_InnerCorner | companion | 8 x 8 x 0.61 | 8 x 8 x 0 | 24,576 | 0 | centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height) |
| ORRA-1647_TidePoolHigh_Awash | primary | 4.21 x 3.76 x 0.9 | one-off | 73,308 | 13 | centre of the pool, z = 0 at the surrounding rock-shelf grade; the skirt dips to -0.35 m |
| ORRA-1647_TidePoolHigh_WaterSurface | companion | 4.22 x 3.68 x 0.01 | one-off | 18,912 | 0 | same origin as ORRA-1647_TidePoolHigh_Awash |
| ORRA-1648_FoamHigh_WrackBand | primary | 4 x 1.94 x 0.09 | 4 x 0 x 0 | 6,656 | 0 | same origin as ORRA-1649_SandHigh_SwashTop (centre of its 4 x 4 m strip) |
| ORRA-1649_SandHigh_SwashTop | primary | 4 x 4 x 0.72 | 4 x 0 x 0 | 46,269 | 17 | centre of the 4 x 4 m strip, z = 0 at the landward edge (y = +2); sea on -Y |
| ORRA-1649_SandHigh_WaterSurface | companion | 4 x 3.35 x 0.03 | 4 x 0 x 0 | 14,322 | 0 | same origin as ORRA-1649_SandHigh_SwashTop |
| ORRA-1650_PathHigh_FullFlood | primary | 4.01 x 4.12 x 0.46 | 4 x 0 x 0 | 52,436 | 8 | centre of the 4 x 4 m patch, z = 0 at both verges (y = +-2); path runs along X |
| ORRA-1650_PathHigh_WaterSurface | companion | 4 x 2.88 x 0 | 4 x 0 x 0 | 13,080 | 0 | same origin as ORRA-1650_PathHigh_FullFlood |
| ORRA-1651_PuddleHigh_JoinedPools | primary | 4.18 x 2.16 x 0.01 | one-off | 8,466 | 0 | middle of the puddles, z = 0 on the ground |
| ORRA-1652_ChuteHigh_Torrent | primary | 4 x 1.6 x 1.37 | 4 x 0 x -0.8 | 53,606 | 4 | top of the run on the centre line, z = 0 at grade; water runs down +X |
| ORRA-1652_ChuteHigh_WaterSurface | companion | 4 x 0.64 x 0.8 | 4 x 0 x -0.8 | 5,120 | 0 | same origin as ORRA-1652_ChuteHigh_Torrent |
| ORRA-1653_SpringHigh_ThreeSpouts | primary | 4.82 x 3.61 x 2 | one-off | 80,282 | 13 | centre of the half-round basin front, z = 0 at paving grade; opens towards -Y, mound on +Y |
| ORRA-1653_SpringHigh_WaterSurface | companion | 2.4 x 2.4 x 1 | one-off | 4,500 | 0 | same origin as ORRA-1653_SpringHigh_ThreeSpouts |
| ORRA-1654_FordHigh_AwashStones | primary | 4.05 x 3.2 x 1.71 | 4 x 0 x 0 | 57,395 | 12 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-1654_FordHigh_WaterSurface | companion | 4 x 2.85 x 0.02 | 4 x 0 x 0 | 8,814 | 0 | same origin as ORRA-1654_FordHigh_AwashStones |
| ORRA-1655_MarshHigh_DrownedReeds | primary | 4.07 x 4.41 x 2.23 | 4 x 0 x 0 | 59,472 | 3 | centre of the 4 x 4 m strip, z = 0 at the dry edge (y = +2); open water on -Y |
| ORRA-1655_MarshHigh_WaterSurface | companion | 4 x 3.95 x 0 | 4 x 0 x 0 | 12,780 | 0 | same origin as ORRA-1655_MarshHigh_DrownedReeds |
| ORRA-1656_GravelHigh_ScouredLag | primary | 4 x 4 x 0.53 | 4 x 4 x 0 | 168,762 | 7 | centre of the 4 x 4 m tile, z = 0 = mean bed height; flow is +X |
| ORRA-1656_GravelHigh_WaterSurface | companion | 4 x 4 x 0.08 | 4 x 4 x 0 | 20,000 | 0 | same origin as ORRA-1656_GravelHigh_ScouredLag |
| ORRA-1657_CanalHigh_OverflowWeir | primary | 4 x 2.4 x 2.35 | 4 x 0 x 0 | 93,929 | 10 | start of the run at the coping face line (y = 0), z = 0 at the towpath; canal on -Y, land on +Y |
| ORRA-1657_CanalHigh_WaterSurface | companion | 4 x 3.2 x 0.05 | 4 x 0 x 0 | 4,420 | 0 | same origin as ORRA-1657_CanalHigh_OverflowWeir |
| ORRA-1658_FallHigh_FullSpate | primary | 4.4 x 5.45 x 4.59 | one-off | 88,865 | 5 | stream inlet on the centre line, z = 0 at bank grade; flow is +X, fall at x about 1.12 |
| ORRA-1658_FallHigh_WaterSheets | companion | 4.2 x 5.2 x 3.66 | one-off | 19,936 | 0 | same origin as ORRA-1658_FallHigh_FullSpate |
| ORRA-1659_MillraceHigh_SpillGate | primary | 4 x 2.19 x 2.67 | 4 x 0 x 0 | 93,289 | 15 | upstream end on the channel centre line, z = 0 at the coping; flow is +X |
| ORRA-1659_MillraceHigh_WaterSurface | companion | 4 x 1.8 x 0.37 | one-off | 5,156 | 0 | same origin as ORRA-1659_MillraceHigh_SpillGate |
| ORRA-1660_WeirHigh_Drowned | primary | 4 x 4.8 x 1.63 | 4 x 0 x 0 | 86,582 | 6 | start of the crest line (x = 0, y = 0), z = 0 at bank grade; water flows towards -Y |
| ORRA-1660_WeirHigh_WaterSheet | companion | 4 x 4.8 x 0.79 | 4 x 0 x 0 | 12,384 | 0 | same origin as ORRA-1660_WeirHigh_Drowned |
| ORRA-2141_StreamLow_GravelBars | primary | 4.03 x 3.24 x 0.8 | 4 x 0 x 0 | 52,926 | 30 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-2141_StreamLow_WaterSurface | companion | 4 x 1.6 x 0.01 | 4 x 0 x 0 | 3,820 | 0 | same origin as ORRA-2141_StreamLow_GravelBars |
| ORRA-2141_StreamLow_StepDownSheet | companion | 4 x 2.2 x 0.2 | 4 x 0 x 0 | 5,598 | 0 | same origin as ORRA-2141_StreamLow_GravelBars |
| ORRA-2142_BendLow_PointBar | primary | 5.34 x 4.4 x 0.84 | one-off | 59,501 | 30 | upstream end on the centre line, z = 0 at bank grade; flow enters along +X and leaves turned 45 degrees left (+Y) |
| ORRA-2142_BendLow_WaterSurface | companion | 4.8 x 3.1 x 0.01 | one-off | 6,554 | 0 | same origin as ORRA-2142_BendLow_PointBar |
| ORRA-2143_DitchLow_SiltedUp | primary | 4.01 x 2.36 x 1.21 | 4 x 0 x 0 | 63,983 | 3 | start of the run on the centre line, z = 0 at field grade; flow is +X |
| ORRA-2143_DitchLow_WaterSurface | companion | 3.4 x 0.45 x 0 | one-off | 5,604 | 0 | same origin as ORRA-2143_DitchLow_SiltedUp |
| ORRA-2144_PondLow_EmptyBasin | primary | 3.76 x 3.76 x 1.2 | one-off | 105,478 | 34 | centre of the basin, z = 0 at paving grade |
| ORRA-2144_PondLow_WaterSurface | companion | 1.45 x 1.4 x 0 | one-off | 13,458 | 0 | same origin as ORRA-2144_PondLow_EmptyBasin |
| ORRA-2145_CisternLow_PoolSurface | primary | 3.99 x 2.59 x 0 | one-off | 14,598 | 0 | same origin as ORRA-2145_CisternLow_Basin |
| ORRA-2145_CisternLow_Basin | companion | 4.72 x 3.4 x 2.16 | one-off | 150,742 | 14 | centre of the cistern, z = 0 at yard grade |
| ORRA-2146_HarborLow_MudEdge | primary | 8 x 7.31 x 0.15 | 8 x 8 x 0 | 28,394 | 0 | centre of the 8 x 8 m tile, z = 0 = water level (place at low water, 2.4 m below the quay) |
| ORRA-2146_HarborLow_MudApron | companion | 8 x 3.45 x 1.6 | 8 x 0 x 0 | 79,222 | 3 | same origin as ORRA-2146_HarborLow_MudEdge (centre of its 8 x 8 m tile, z = 0 at the low water level) |
| ORRA-2147_TidePoolLow_Drained | primary | 4.51 x 3.18 x 1.01 | one-off | 93,138 | 13 | centre of the pool, z = 0 at the surrounding rock-shelf grade; the skirt dips to -0.35 m |
| ORRA-2147_TidePoolLow_WaterSurface | companion | 2.06 x 1.48 x 0 | one-off | 10,094 | 0 | same origin as ORRA-2147_TidePoolLow_Drained |
| ORRA-2148_FoamLow_DriedLace | primary | 4 x 1.5 x 0.24 | 4 x 0 x 0 | 15,360 | 0 | same origin as ORRA-2149_SandLow_RippleFlats (centre of its 4 x 4 m strip) |
| ORRA-2149_SandLow_RippleFlats | primary | 4 x 4 x 0.56 | 4 x 0 x 0 | 46,114 | 2 | centre of the 4 x 4 m strip, z = 0 at the landward edge (y = +2); sea on -Y |
| ORRA-2149_SandLow_WaterSurface | companion | 4 x 2.98 x 0.41 | 4 x 0 x 0 | 7,178 | 0 | same origin as ORRA-2149_SandLow_RippleFlats |
| ORRA-2150_PathLow_MudCracks | primary | 4 x 4.13 x 0.38 | 4 x 0 x 0 | 58,314 | 4 | centre of the 4 x 4 m patch, z = 0 at both verges (y = +-2); path runs along X |
| ORRA-2150_PathLow_WaterSurface | companion | 2.88 x 1.57 x 0 | one-off | 2,686 | 0 | same origin as ORRA-2150_PathLow_MudCracks |
| ORRA-2151_PuddleLow_DryingRim | primary | 1.63 x 1.07 x 0 | one-off | 7,676 | 0 | middle of the puddle, z = 0 on the ground |
| ORRA-2151_PuddleLow_MudPatch | companion | 3.02 x 2 x 0.16 | one-off | 28,023 | 0 | middle of the hollow, z = 0 on the ground; at most 5 cm high at the plates, the outer rim runs 1.5 cm into the ground |
| ORRA-2152_ChuteLow_SiltSteps | primary | 4.03 x 1.6 x 1.18 | 4 x 0 x -0.8 | 54,724 | 3 | top of the run on the centre line, z = 0 at grade; water runs down +X |
| ORRA-2152_ChuteLow_WaterSurface | companion | 4 x 0.13 x 0.8 | 4 x 0 x -0.8 | 384 | 0 | same origin as ORRA-2152_ChuteLow_SiltSteps |
| ORRA-2153_SpringLow_DripBasin | primary | 4.82 x 3.61 x 2.01 | one-off | 89,523 | 13 | centre of the half-round basin front, z = 0 at paving grade; opens towards -Y, mound on +Y |
| ORRA-2153_SpringLow_WaterSurface | companion | 2.42 x 1.26 x 0.22 | one-off | 13,020 | 0 | same origin as ORRA-2153_SpringLow_DripBasin |
| ORRA-2154_FordLow_GravelCrossing | primary | 4 x 3.29 x 1.25 | 4 x 0 x 0 | 80,742 | 37 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-2154_FordLow_WaterSurface | companion | 4 x 1.7 x 0.01 | 4 x 0 x 0 | 3,868 | 0 | same origin as ORRA-2154_FordLow_GravelCrossing |
| ORRA-2155_MarshLow_MudFlat | primary | 4.01 x 4.07 x 2.13 | 4 x 0 x 0 | 72,480 | 3 | centre of the 4 x 4 m strip, z = 0 at the dry edge (y = +2); open water on -Y |
| ORRA-2155_MarshLow_WaterSurface | companion | 4 x 1.92 x 0 | 4 x 0 x 0 | 7,782 | 0 | same origin as ORRA-2155_MarshLow_MudFlat |
| ORRA-2156_GravelLow_BraidedBars | primary | 4 x 4 x 0.47 | 4 x 4 x 0 | 108,857 | 24 | centre of the 4 x 4 m tile, z = 0 = mean bed height; flow is +X |
| ORRA-2156_GravelLow_WaterSurface | companion | 4 x 4 x 0 | 4 x 4 x 0 | 33,104 | 0 | same origin as ORRA-2156_GravelLow_BraidedBars |
| ORRA-2157_CanalLow_ExposedFooting | primary | 4 x 2.4 x 1.94 | 4 x 0 x 0 | 117,959 | 6 | start of the run at the coping face line (y = 0), z = 0 at the towpath; canal on -Y, land on +Y |
| ORRA-2157_CanalLow_WaterSurface | companion | 4 x 2.02 x 0 | 4 x 0 x 0 | 3,694 | 0 | same origin as ORRA-2157_CanalLow_ExposedFooting |
| ORRA-2158_FallLow_ThreadOnRock | primary | 4.3 x 5.2 x 4.62 | one-off | 104,554 | 5 | stream inlet on the centre line, z = 0 at bank grade; flow is +X, fall at x about 1.02 |
| ORRA-2158_FallLow_WaterThreads | companion | 3.68 x 5 x 3.58 | one-off | 13,950 | 0 | same origin as ORRA-2158_FallLow_ThreadOnRock |
| ORRA-2159_MillraceLow_DryRepair | primary | 4 x 1.78 x 2.67 | 4 x 0 x 0 | 93,767 | 13 | upstream end on the channel centre line, z = 0 at the coping; flow is +X |
| ORRA-2159_MillraceLow_WaterSurface | companion | 3.99 x 0.9 x 0.53 | one-off | 6,920 | 0 | same origin as ORRA-2159_MillraceLow_DryRepair |
| ORRA-2159_MillraceLow_GateLeaf | companion | 0.59 x 0.88 x 0.07 | one-off | 4,496 | 1 | middle of the underside; lies flat, z = 0 on the ground |
| ORRA-2160_WeirLow_DryCrest | primary | 4 x 4.8 x 1.61 | 4 x 0 x 0 | 88,690 | 6 | start of the crest line (x = 0, y = 0), z = 0 at bank grade; water flows towards -Y |
| ORRA-2160_WeirLow_WaterSheet | companion | 4 x 4.8 x 0.92 | 4 x 0 x 0 | 24,794 | 0 | same origin as ORRA-2160_WeirLow_DryCrest |
| ORRA-2641_StreamGreen_SedgeBanks | primary | 4.24 x 3.37 x 1.31 | 4 x 0 x 0 | 73,043 | 22 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-2641_StreamGreen_WaterSurface | companion | 4 x 2.2 x 0.01 | 4 x 0 x 0 | 6,282 | 0 | same origin as ORRA-2641_StreamGreen_SedgeBanks |
| ORRA-2642_BendGreen_UndercutRoots | primary | 5.35 x 4.42 x 1.51 | one-off | 70,486 | 30 | upstream end on the centre line, z = 0 at bank grade; flow enters along +X and leaves turned 45 degrees left (+Y) |
| ORRA-2642_BendGreen_WaterSurface | companion | 5.01 x 3.64 x 0.01 | one-off | 10,702 | 0 | same origin as ORRA-2642_BendGreen_UndercutRoots |
| ORRA-2643_DitchGreen_FernedSides | primary | 4.07 x 2.42 x 1.23 | 4 x 0 x 0 | 77,441 | 3 | start of the run on the centre line, z = 0 at field grade; flow is +X |
| ORRA-2643_DitchGreen_WaterSurface | companion | 4 x 0.66 x 0.01 | 4 x 0 x 0 | 5,908 | 0 | same origin as ORRA-2643_DitchGreen_FernedSides |
| ORRA-2644_PondGreen_LilyBasin | primary | 4.01 x 3.96 x 1.13 | one-off | 113,288 | 34 | centre of the basin, z = 0 at paving grade |
| ORRA-2644_PondGreen_WaterSurface | companion | 3.18 x 3.18 x 0 | one-off | 9,120 | 0 | same origin as ORRA-2644_PondGreen_LilyBasin |
| ORRA-2645_CisternGreen_PoolSurface | primary | 4.03 x 2.6 x 0.05 | one-off | 32,364 | 0 | same origin as ORRA-2645_CisternGreen_Basin |
| ORRA-2645_CisternGreen_Basin | companion | 4.92 x 3.95 x 3.26 | one-off | 180,645 | 12 | centre of the cistern, z = 0 at yard grade |
| ORRA-2646_HarborGreen_WeedEdge | primary | 8 x 8 x 0.15 | 8 x 8 x 0 | 30,656 | 0 | centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height) |
| ORRA-2646_HarborGreen_WallFringe | companion | 7.61 x 1 x 0.84 | one-off | 87,712 | 0 | same origin as ORRA-2646_HarborGreen_WeedEdge (centre of its 8 x 8 m tile, z = 0 at the water level); the wall face is y = +4 |
| ORRA-2647_TidePoolGreen_KelpRim | primary | 3.81 x 3.52 x 1.2 | one-off | 107,637 | 13 | centre of the pool, z = 0 at the surrounding rock-shelf grade; the skirt dips to -0.35 m |
| ORRA-2647_TidePoolGreen_WaterSurface | companion | 2.12 x 1.89 x 0 | one-off | 11,072 | 0 | same origin as ORRA-2647_TidePoolGreen_KelpRim |
| ORRA-2648_FoamGreen_WeedLine | primary | 4 x 1.5 x 0.17 | 4 x 0 x 0 | 15,360 | 0 | same origin as ORRA-2649_SandGreen_DuneEdge (centre of its 4 x 4 m strip) |
| ORRA-2649_SandGreen_DuneEdge | primary | 4.06 x 4.25 x 1.27 | 4 x 0 x 0 | 72,505 | 15 | centre of the 4 x 4 m strip, z = 0 at the landward edge (y = +2); sea on -Y |
| ORRA-2649_SandGreen_WaterSurface | companion | 4 x 1.86 x 0.01 | 4 x 0 x 0 | 7,216 | 0 | same origin as ORRA-2649_SandGreen_DuneEdge |
| ORRA-2650_PathGreen_RushMargins | primary | 4.03 x 4.19 x 0.88 | 4 x 0 x 0 | 54,866 | 4 | centre of the 4 x 4 m patch, z = 0 at both verges (y = +-2); path runs along X |
| ORRA-2650_PathGreen_WaterSurface | companion | 4 x 2.27 x 0 | 4 x 0 x 0 | 8,318 | 0 | same origin as ORRA-2650_PathGreen_RushMargins |
| ORRA-2651_PuddleGreen_GrassEdge | primary | 1.81 x 1.18 x 0 | one-off | 7,196 | 0 | middle of the puddle, z = 0 on the ground |
| ORRA-2651_PuddleGreen_TurfRing | companion | 3.66 x 2.38 x 0.39 | one-off | 27,390 | 0 | middle of the hollow, z = 0 on the ground; the turf rises 4 cm round the puddle and runs 1.5 cm into the ground at its outer edge |
| ORRA-2652_ChuteGreen_RootLifted | primary | 4.06 x 1.95 x 1.33 | 4 x 0 x -0.8 | 77,105 | 3 | top of the run on the centre line, z = 0 at grade; water runs down +X |
| ORRA-2652_ChuteGreen_WaterSurface | companion | 4 x 0.63 x 0.83 | 4 x 0 x -0.8 | 1,540 | 0 | same origin as ORRA-2652_ChuteGreen_RootLifted |
| ORRA-2653_SpringGreen_MossGrotto | primary | 4.82 x 3.61 x 3.11 | one-off | 137,517 | 13 | centre of the half-round basin front, z = 0 at paving grade; opens towards -Y, mound on +Y |
| ORRA-2653_SpringGreen_WaterSurface | companion | 2.4 x 2.3 x 0.47 | one-off | 4,876 | 0 | same origin as ORRA-2653_SpringGreen_MossGrotto |
| ORRA-2654_FordGreen_TussockStones | primary | 4.02 x 3.35 x 1.3 | 4 x 0 x 0 | 87,148 | 19 | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-2654_FordGreen_WaterSurface | companion | 4 x 2.2 x 0.01 | 4 x 0 x 0 | 6,920 | 0 | same origin as ORRA-2654_FordGreen_TussockStones |
| ORRA-2655_MarshGreen_SedgeCarr | primary | 5.05 x 4.38 x 2.52 | 4 x 0 x 0 | 107,464 | 14 | centre of the 4 x 4 m strip, z = 0 at the dry edge (y = +2); open water on -Y |
| ORRA-2655_MarshGreen_WaterSurface | companion | 4 x 2.58 x 0 | 4 x 0 x 0 | 11,074 | 0 | same origin as ORRA-2655_MarshGreen_SedgeCarr |
| ORRA-2656_GravelGreen_WillowherbBar | primary | 4 x 4 x 1.19 | 4 x 4 x 0 | 136,236 | 8 | centre of the 4 x 4 m tile, z = 0 = mean bed height; flow is +X |
| ORRA-2656_GravelGreen_WaterSurface | companion | 4 x 4 x 0.01 | 4 x 4 x 0 | 21,118 | 0 | same origin as ORRA-2656_GravelGreen_WillowherbBar |
| ORRA-2657_CanalGreen_TurfBank | primary | 4 x 2.47 x 3.34 | 4 x 0 x 0 | 92,546 | 8 | start of the run at the coping face line (y = 0), z = 0 at the towpath; canal on -Y, land on +Y |
| ORRA-2657_CanalGreen_WaterSurface | companion | 4 x 2.27 x 0 | 4 x 0 x 0 | 4,716 | 0 | same origin as ORRA-2657_CanalGreen_TurfBank |
| ORRA-2658_FallGreen_FernCliff | primary | 4.88 x 5.2 x 6.55 | one-off | 147,578 | 5 | stream inlet on the centre line, z = 0 at bank grade; flow is +X, fall at x about 1.05 |
| ORRA-2658_FallGreen_WaterSheets | companion | 4.2 x 5.2 x 3.52 | one-off | 19,854 | 0 | same origin as ORRA-2658_FallGreen_FernCliff |
| ORRA-2659_MillraceGreen_Abandoned | primary | 4.03 x 2.44 x 2.71 | 4 x 0 x 0 | 110,292 | 13 | upstream end on the channel centre line, z = 0 at the coping; flow is +X |
| ORRA-2659_MillraceGreen_WaterSurface | companion | 4 x 0.9 x 0.15 | one-off | 5,830 | 0 | same origin as ORRA-2659_MillraceGreen_Abandoned |
| ORRA-2660_WeirGreen_BreachedMossy | primary | 4.45 x 4.8 x 2.05 | 4 x 0 x 0 | 137,058 | 8 | start of the crest line (x = 0, y = 0), z = 0 at bank grade; water flows towards -Y |
| ORRA-2660_WeirGreen_WaterSheet | companion | 4 x 4.8 x 0.86 | 4 x 0 x 0 | 19,788 | 0 | same origin as ORRA-2660_WeirGreen_BreachedMossy |

### Notes per asset

* **ORRA-1641_StreamHigh_DrownedBanks**: Stream at high water: the left bank has become a drowned grass shelf, a drifted trunk lies jammed on the right bank, a scour hole lies in front of the big stone, and a line of leaves and stems shows how far the water came. Both ends equal ORRA-0141 exactly, only the water stands 13 cm higher.
* **ORRA-1641_StreamHigh_WaterSurface**: Fast, full sheet at z = -0.05: 13 cm above the ordinary stream level, so join it only to other high-water sheets or to StreamHigh_StepDownSheet.
* **ORRA-1641_StreamHigh_StepDownSheet**: Goes in place of StreamHigh_WaterSurface on the LAST high-water piece: the level runs down from z = -0.05 to -0.18, where the ordinary stream sheets of ORRA-0141 go on.
* **ORRA-1642_BendHigh_Overbank**: Bend at high water: the inner gravel bank stands under a hand of water, the outer bank has caught a jam of drifted trunks and brushwood. Both ends equal ORRA-0141 / 0142; water at z = -0.05.
* **ORRA-1642_BendHigh_WaterSurface**: High-water sheet of the bend at z = -0.05; U runs along the bend.
* **ORRA-1643_DitchHigh_BrimFull**: Pitched ditch running brim-full at z = -0.14, with a low sill in the left side where the flood leaves over two slabs instead of over the whole field, and an iron level staff. The section at both ends is that of ORRA-0143.
* **ORRA-1643_DitchHigh_WaterSurface**: Water at z = -0.14; a tongue runs out over the sill at x = 1.6 to 2.4 and ends at the module edge y = +1.0 at z = -0.158.
* **ORRA-1644_PondHigh_OverflowLip**: Pond filled to the brim: in the middle of each lobe the coping is cut down to a spout and the water runs over four lips into a dished ring of wet paving. Water at z = +0.345, 12 cm above the ordinary pond ORRA-0144. The paving ring is 0.36 m wide; let a drain take it at one of the corners.
* **ORRA-1644_PondHigh_WaterSurface**: Pond surface at z = +0.345, the bell and curtain of the bowl, four spilling lips and the film on the paving ring, in one mesh.
* **ORRA-1645_CisternHigh_PoolSurface**: Pool at z = -0.06 with the inlet jet and the run through the overflow gutter. R = depth over 1.6 m, so the drowned steps show as lighter bands.
* **ORRA-1645_CisternHigh_Basin**: Village cistern filled to 6 cm below yard grade: the steps are drowned to the first tread, a slot in the coping lets the surplus out into a stone gutter, and a copper float on a chain moves a weight in front of a level board. 4.0 x 2.6 m clear, 1.6 m deep. The gutter reaches 1.44 m beyond the coping; its bed lies 12 to 14 cm below grade.
* **ORRA-1646_HarborHigh_WallSurge**: Edge tile for high water with a swell running along the quay: water heaped up to 0.3 m against the wall, a thin white sheet climbing it, a returning wave 1.7 m out. y = +4 stands at the wall; the side edges and the open edge have the wave heights of ORRA-0146, so ordinary tiles join. Raise the whole harbour plane with the tide, not this tile alone.
* **ORRA-1646_HarborHigh_InnerCorner**: Tile for an INNER quay corner, walls at y = +4 and x = +4: the swell piles up and foam turns in the corner. The two open edges (x = -4, y = -4) equal ORRA-0146.
* **ORRA-1647_TidePoolHigh_Awash**: Rock rim with three breaches, washed over by the rising tide: water at z = +0.13 stands inside and outside, only the higher blocks are dry, long weed streams with the current towards the largest breach. About 4.2 x 3.6 m.
* **ORRA-1647_TidePoolHigh_WaterSurface**: One sheet at z = +0.13 inside and outside the rim, foam in the three breaches. Where the harbour plane or a Water body reaches the pool at this height, use that and leave this sheet out.
* **ORRA-1648_FoamHigh_WrackBand**: Thick, yellowish foam left at the top of the tide: a 4.0 x 1.5 m card with raised clots (up to 4 to 5 cm), draped on the bays of ORRA-1649. Own texture set M_BM_FoamWrack, tileable along X, V = 1 landward. On other ground use the texture as a Deferred Decal of 4.0 x 1.5 m.
* **ORRA-1649_SandHigh_SwashTop**: Beach at the top of the tide: the swash has cut a low step (about 10 cm) in three bays and thrown weed, shells and sticks above it. Water at z = -0.10. Both side edges have the profile of ORRA-0149, so the strips can be mixed; the step runs out before the joint.
* **ORRA-1649_SandHigh_WaterSurface**: Sea edge at z = -0.10 with one low incoming ridge. Replace it by the harbour plane or a Water body where one reaches this far.
* **ORRA-1650_PathHigh_FullFlood**: Path under a hand of water from verge to verge, with an emergency walk: planks on four stone blocks, 0.64 m wide, top at z = +0.12. The ground at both ends is that of ORRA-0150, the walk joins itself with a 3 cm gap over the joint.
* **ORRA-1650_PathHigh_WaterSurface**: Still flood water at z = -0.03, muddy: use a browner tint than the stream. R = depth over 0.25 m.
* **ORRA-1651_PuddleHigh_JoinedPools**: Four puddles that have run together in heavy rain, about 4 x 2.6 m, with three islands left open in the mesh and six frozen drop rings. G is the EDGE mask: opacity = 1 - G. No collision. For even paving: the film floats 1 mm above the ground.
* **ORRA-1652_ChuteHigh_Torrent**: The stepped chute in full flow: kerbs raised by 0.20 m so that the water does not jump out, and a sloping iron screen at the top that has caught branches and leaves. Section and joints of ORRA-0152; the higher kerbs need a run of their own.
* **ORRA-1652_ChuteHigh_WaterSurface**: White, fast sheet about 0.10 to 0.14 m deep over the steps, a standing roller behind every step. Tiles along the slope.
* **ORRA-1653_SpringHigh_ThreeSpouts**: Spring niche after long rain: three stone spouts instead of the cleft, thick moss and ferns on the wall, the basin 1.5 cm above its ordinary level and a full outflow. Size and outlet of ORRA-0153, so the same channel fits.
* **ORRA-1653_SpringHigh_WaterSurface**: Three jets, basin (z = -0.045) and a full outflow in one mesh.
* **ORRA-1654_FordHigh_AwashStones**: Crossing for high water: five tall squared blocks with a cutwater on the upstream side stand 15 cm above the flood (z = +0.10), gaps of 0.13 to 0.18 m, a hand rope on two banded posts downstream. The path crosses along Y at x = 2; ends as ORRA-0141.
* **ORRA-1654_FordHigh_WaterSurface**: High-water sheet at z = -0.05 with a pillow in front of every block and long wakes behind.
* **ORRA-1655_MarshHigh_DrownedReeds**: Reed marsh in flood: the water (z = -0.02) reaches the grass, the reeds stand in it up to half their height, and broken stems have drifted together into five mats. Ground at both side edges is that of ORRA-0155. Reed blades sit on their own two-sided slot: put wind only there.
* **ORRA-1655_MarshHigh_WaterSurface**: Still, tannin-brown flood water at z = -0.02. R = depth over 0.4 m.
* **ORRA-1656_GravelHigh_ScouredLag**: River bed after a flood: the fine gravel is washed out, a pavement of cobbles is left, and six boulders sit in the holes the current has dug round them, each with a gravel tail downstream (+X). All four edges have the height of ORRA-0156, so the tiles can be mixed.
* **ORRA-1656_GravelHigh_WaterSurface**: Fast, shallow sheet at z = +0.12, flowing +X, with pillows and wakes at the boulders. Tiles on all four sides with itself.
* **ORRA-1657_CanalHigh_OverflowWeir**: Canal edge with a full canal (water at z = -0.12): one coping stone is replaced by a low sill of 0.85 m, over which the surplus runs in a paved gutter across the towpath to +Y. Flood boards 0.36 m high stand in iron posts on both sides. Wall, coping line and joints are those of ORRA-0157.
* **ORRA-1657_CanalHigh_WaterSurface**: Canal sheet at z = -0.12, drawn towards the sill, and the thin sheet that crosses the towpath.
* **ORRA-1658_FallHigh_FullSpate**: Waterfall in flood: the sheet leaves the lip over 3.4 m of width, strikes a ledge 1.6 m down that stands 0.75 m out, and falls again into the pool. The rock differs from ORRA-0158, not only the water. Inlet as ORRA-0141 in high water (z = -0.05), pool at z = -3.70.
* **ORRA-1658_FallHigh_WaterSheets**: Inlet, two falling sheets, the white water on the ledge and the pool in one mesh. Add spray at (2.0, 0, -1.4) and (2.8, 0, -3.5).
* **ORRA-1659_MillraceHigh_SpillGate**: Millrace with the gate shut in high water: the head stands at z = -0.08 and leaves through a spillway 0.65 m wide in the +Y wall, before the gate. The tail water has risen to z = -0.45. The spillway ends at y = 1.35, z = -0.20: lead it into a ditch or gutter there. Wheel axle, joints and section as ORRA-0159.
* **ORRA-1659_MillraceHigh_WaterSurface**: Head water at z = -0.08, sheet over the spillway, still tail water at z = -0.45, and three leaks between the gate boards.
* **ORRA-1660_WeirHigh_Drowned**: Weir under flood: 0.25 m of water over the crest and a tail water so high (z = -0.75) that the four steps are drowned under one smooth tongue and a standing roller. A drift log lies across the crest. Stones, joints and size as ORRA-0160.
* **ORRA-1660_WeirHigh_WaterSheet**: Flood sheet: smooth tongue over the crest, standing roller at y about -2.1. Head z = -0.05, tail z = -0.75.
* **ORRA-2141_StreamLow_GravelBars**: Stream at the end of a dry spell: two gravel bars stand clear, the water has drawn back into a winding low channel, and a pale-green band shows the ordinary level. Ends as ORRA-0141; water at z = -0.37.
* **ORRA-2141_StreamLow_WaterSurface**: Low-water sheet at z = -0.37, 19 cm below the ordinary level: join it to other low-water sheets or to StreamLow_StepDownSheet.
* **ORRA-2141_StreamLow_StepDownSheet**: Goes in place of StreamLow_WaterSurface on the FIRST low-water piece: the level runs down from z = -0.18 to -0.37 as a riffle.
* **ORRA-2142_BendLow_PointBar**: Bend at low water: a gravel point bar with low ridges fills the inner half, a last pool stands in a hollow of it, and a sunken trunk shows in the outer scour. Both ends equal ORRA-0141 / 0142; water at z = -0.37.
* **ORRA-2142_BendLow_WaterSurface**: Low-water sheet of the bend at z = -0.37 with the cut-off pool on the bar.
* **ORRA-2143_DitchLow_SiltedUp**: Pitched ditch that has not been cleaned: 15 to 20 cm of silt on the invert with a last string of puddles, dried plates, seedlings, and a place in the left slope where the stones have slid into the bed. Section and joints of ORRA-0143; the silt runs out before both ends.
* **ORRA-2143_DitchLow_WaterSurface**: Puddles left in the silt at z = -0.655. They end inside the module: no joint to other water.
* **ORRA-2144_PondLow_EmptyBasin**: Pond drained for cleaning: the copper plug lies beside the iron drain on its chain, two old water lines run round the drum, silt has dried to plates in two of the lobes and a last puddle stands at the drain. Size and joints of ORRA-0144.
* **ORRA-2144_PondLow_WaterSurface**: Last puddle round the drain.
* **ORRA-2145_CisternLow_PoolSurface**: What is left in the cistern: a sheet at z = -1.38 that ends against the silt. R = depth over 0.5 m.
* **ORRA-2145_CisternLow_Basin**: Village cistern in a dry season: four old water lines on the walls, a cone of silt under the dry inlet, a ladder let down for the cleaning, and 20 cm of water left at the foot of the steps. 4.0 x 2.6 m clear, 1.6 m deep.
* **ORRA-2146_HarborLow_MudEdge**: Edge tile for low water: the sheet stops on a mud apron in front of the wall instead of at the wall, with a ragged wet line. The G channel is the edge mask along that line. The open edge (y = -4) and the outer half of both side edges have the wave heights of ORRA-0146. Use it together with ORRA-2146_HarborLow_MudApron.
* **ORRA-2146_HarborLow_MudApron**: Strip of foreshore at the foot of the quay wall, 8 m long and about 3.4 m wide: mud with drain channels, rubble, weed, mussels, a mooring chain and the ribs of an old punt. Repeats along X. Its outer edge lies 0.5 to 0.6 m under water; on the ordinary sea bed (z = -4.0 at the quay) let the bed rise to it or keep it out of sight.
* **ORRA-2147_TidePoolLow_Drained**: Long tide pool some hours after the ebb: the water has sunk 24 cm below its notch, a white salt line and a green one mark the old level, weed lies flat on the rock, mussels sit round the foot. About 4.7 x 2.9 m, its own outline.
* **ORRA-2147_TidePoolLow_WaterSurface**: Still water left in the middle of the pool at z = -0.22.
* **ORRA-2148_FoamLow_DriedLace**: Thin, broken lines of foam that dry on the flat as the tide goes out: a 4.0 x 1.5 m card with five fading lines, laid on the ripples of ORRA-2149. Own texture set M_BM_FoamLace, tileable along X, V = 1 landward. On other ground use the texture as a Deferred Decal of 4.0 x 1.5 m.
* **ORRA-2149_SandLow_RippleFlats**: Beach at low water: broad ripples over the lower half, three shallow basins that hold water, worm casts and shells, an old drift line high up. Water at z = -0.50. Side edges as ORRA-0149, so the strips can be mixed.
* **ORRA-2149_SandLow_WaterSurface**: Edge of the sea at z = -0.50 and three still pools at their own levels (z about -0.22, -0.33, -0.09).
* **ORRA-2150_PathLow_MudCracks**: The same path after a dry week: mud plates curl in the ruts and hollows, a drift line runs along both verges, a last puddle stands in the deepest rut. Ground heights are exactly those of ORRA-0150, so both can lie next to each other.
* **ORRA-2150_PathLow_WaterSurface**: Puddles at z = -0.105 in the deepest parts of the hollows.
* **ORRA-2151_PuddleLow_DryingRim**: The last of a puddle, about 1.4 x 0.9 m, still and without drop rings; its outline follows the mud of ORRA-2151_PuddleLow_MudPatch. On that patch lift the film to z = +0.014; alone on even ground it lies at z = 0. G is the EDGE mask: opacity = 1 - G. No collision.
* **ORRA-2151_PuddleLow_MudPatch**: Mud hollow for ORRA-2151_PuddleLow_DryingRim: wet silt in the middle, six drying rings, curled plates round the edge. About 3 x 2 m, own outline. Lies on even ground, no collision needed. The film goes in at z = +0.014.
* **ORRA-2152_ChuteLow_SiltSteps**: The stepped chute in a dry season: the slabs leave a low-flow groove 0.10 m wide in the middle, silt has settled on most steps and small plants have rooted in it, a green line on the kerbs marks the ordinary level. One slab has sunk by 1 cm. Section and joints of ORRA-0152, so the runs can be mixed.
* **ORRA-2152_ChuteLow_WaterSurface**: A trickle about 0.10 m wide that stays in the groove. Tiles along the slope.
* **ORRA-2153_SpringLow_DripBasin**: Spring niche in a dry summer: the cleft only drips. The hard water has built a lime crust with small stalactites under it, a glazed bowl stands below the drops, the basin has sunk 18 cm below its ordinary line and the outlet is dry. Size and outlet of ORRA-0153, so the same channel fits.
* **ORRA-2153_SpringLow_WaterSurface**: Still water left in the basin at z = -0.24 with two drop rings, the full bowl and four falling drops.
* **ORRA-2154_FordLow_GravelCrossing**: Cart ford at low water: a gravel ramp 1.9 m wide, worn into two ruts 1.24 m apart, crosses the bed along Y at x = 2; the little water left (z = -0.37) runs under it through a box of side stones and five cover slabs, 0.37 m wide and 0.16 m high. Slopes of about 15 degrees. Four marker posts. Ends as ORRA-0141.
* **ORRA-2154_FordLow_WaterSurface**: Low-water sheet at z = -0.37 that passes under the ramp through the culvert.
* **ORRA-2155_MarshLow_MudFlat**: Reed marsh after weeks without rain: bare mud with a creek that still holds water (z = -0.40), curled plates on the higher part, broken reed stubble and only four green clumps. Ground at both side edges is that of ORRA-0155. Reed blades sit on their own two-sided slot: put wind only there.
* **ORRA-2155_MarshLow_WaterSurface**: Still water in the creek and along the open edge at z = -0.40. R = depth over 0.18 m.
* **ORRA-2156_GravelLow_BraidedBars**: River bed at low water: four dry gravel bars up to 0.17 m high with coarse heads and sandy tails, a winding channel between them, a bleached branch and willow seedlings on the bars. Water at z = +0.01 instead of +0.12. All four edges have the height of ORRA-0156, so the tiles can be mixed; the water sheets cannot.
* **ORRA-2156_GravelLow_WaterSurface**: Shallow sheet at z = +0.01 that runs round the bars, flowing +X. Tiles on all four sides with itself.
* **ORRA-2157_CanalLow_ExposedFooting**: Canal edge with the canal let down to z = -1.35: the wall shows its older water lines, and at its foot the stone footing, a row of twelve pile heads with a bolted waling, a silt bank that lies dry, iron rungs and a mooring chain. Wall, coping line and joints are those of ORRA-0157.
* **ORRA-2157_CanalLow_WaterSurface**: Canal sheet at z = -1.35, 0.85 m below the ordinary level. It ends against the silt bank. R = depth over 0.6 m.
* **ORRA-2158_FallLow_ThreadOnRock**: Waterfall in a dry season: hard water has built a hump of lime under the lip, 1.4 m wide, with moss cushions, ferns and small stalactites; three thin threads of water run down on it. The pool stands 25 cm below its ordinary level (z = -3.95) and no longer flows out. Inlet as ORRA-0141 at low water (z = -0.37).
* **ORRA-2158_FallLow_WaterThreads**: Low inlet (z = -0.37), three threads that lie on the rock, and the pool at z = -3.95. No spray needed.
* **ORRA-2159_MillraceLow_DryRepair**: Millrace laid dry for repair: three stop boards with clay behind them hold the head water at x = 0.35, the guides of the gate are empty (its leaf is a loose piece, ORRA-2159_MillraceLow_GateLeaf), a plank gangway crosses at x = 2, struts hold the walls beside the wheel pit, a ladder leads down, and one coping stone waits on wedges for its mortar. Wheel axle, joints and section as ORRA-0159.
* **ORRA-2159_MillraceLow_WaterSurface**: Head water behind the stop boards at z = -0.26, two small leaks, and shallow puddles on the floor at z = -0.79.
* **ORRA-2159_MillraceLow_GateLeaf**: Gate leaf taken out of the millrace: three wet boards on two battens with iron straps, 0.88 x 0.60 m. Lay it on the bank or lean it on a wall; it fits the guides of ORRA-2159_MillraceLow_DryRepair.
* **ORRA-2160_WeirLow_DryCrest**: Weir at low water: the head has sunk below the crest (z = -0.36), the stones are dry and pale, a gravel bar with grass stands out behind them, and all the water left goes through one crest stone that sits 10 cm lower. A bleached branch lies on the crest. Stones, joints and size as ORRA-0160.
* **ORRA-2160_WeirLow_WaterSheet**: Low head pool (z = -0.36), one thread through the low crest stone and over three steps, tail pool (z = -1.27). The pools tile along X; do not lay more than one thread per run unless that is wanted.
* **ORRA-2641_StreamGreen_SedgeBanks**: Stream that is closing in: sedge tussocks stand on silt shelves on both sides, cress covers the slack water, turf hangs over the banks and long weed streams in the open middle. Ends as ORRA-0141, water at the ordinary z = -0.18, so it joins the first set directly.
* **ORRA-2641_StreamGreen_WaterSurface**: Water at z = -0.18, slow along the sedges, faster in the middle.
* **ORRA-2642_BendGreen_UndercutRoots**: Bend whose outer bank is washed out: the turf hangs up to 20 cm over the water, eight roots of an old alder stool reach down into the stream and hold what is left, one sod has slipped in. Sedge and rush fill the slack inside of the curve. Ends as ORRA-0141 / 0142, water at the ordinary z = -0.18.
* **ORRA-2642_BendGreen_WaterSurface**: Bend water at z = -0.18; the current runs under the overhanging bank.
* **ORRA-2643_DitchGreen_FernedSides**: Pitched ditch under ferns: moss on every stone, turf hanging over both edges, a root as thick as an arm that has crossed the bed, lifted a few stones and dammed up silt, with cress on it. Section, joints and trickle (z = -0.64) of ORRA-0143.
* **ORRA-2643_DitchGreen_WaterSurface**: Trickle at z = -0.64, 8 mm higher behind the root.
* **ORRA-2644_PondGreen_LilyBasin**: Garden pond left to itself: the fountain bowl has become a cushion of moss with ferns, lily pads cover half the water, sword-leaved flag and rush stand in two of the lobes, ivy climbs one of the ball finials. Size, joints and water level (z = +0.22) of ORRA-0144.
* **ORRA-2644_PondGreen_WaterSurface**: Still pond surface at z = +0.22; use the darkest of the water instances.
* **ORRA-2645_CisternGreen_PoolSurface**: Pool at z = -0.62, about half covered by a film of small floating leaves, with sixteen pads and two flowers. The plants sit on their own masked slot; the water below keeps its own material.
* **ORRA-2645_CisternGreen_Basin**: Village cistern that nobody weeds: ferns grow from the joints of all four walls, ivy hangs over the coping, a young tree on the rim has lifted a coping stone by 3 cm and sends its roots down the wall. Water at z = -0.62, three steps are dry. 4.0 x 2.6 m clear, 1.6 m deep.
* **ORRA-2646_HarborGreen_WeedEdge**: Edge tile for a still corner of the harbour: a loose mat of floating weed has gathered against the wall and thins out over 2 m. Wave heights are those of ORRA-0146 everywhere, so ordinary tiles join on all sides; the weed stays 0.25 m inside the side edges. The G channel is the edge mask.
* **ORRA-2646_HarborGreen_WallFringe**: Weed that grows on the wall between the tide lines, 7.8 m long: brown straps hang from their holdfasts to the water and float out, green sea lettuce above, mussels and barnacles between. For any vertical wall at y = +4 of the tile. No collision.
* **ORRA-2647_TidePoolGreen_KelpRim**: Tide pool grown over with weed: long brown straps lie on the water in one slow turn, sea lettuce and red weed line the inner slope, anemones sit deeper, wrack hangs down the outside. Its own outline, about 4.2 x 3.6 m; water at z = +0.05 as in ORRA-0147.
* **ORRA-2647_TidePoolGreen_WaterSurface**: Clear, still water at z = +0.05; the straps of the pool lie 3 to 15 mm above it.
* **ORRA-2648_FoamGreen_WeedLine**: Drift line of weed on thin old foam: single strands in brown, olive, red and straw, 4 m long and 1.5 m wide, tiles along X. It follows the ground of ORRA-2649 and lifts by up to 4 cm along the thickest part. For other beaches project the material as a decal instead.
* **ORRA-2649_SandGreen_DuneEdge**: Upper beach with the foot of a dune: marram grass holds a sand bank up to 0.3 m high, storms have cut its seaward side to a scarp with hanging roots, runners and fleshy sea-shore plants creep back over the sand, a gap has been trodden through at x = 0.7. Side edges as ORRA-0149, water at the ordinary z = -0.30.
* **ORRA-2649_SandGreen_WaterSurface**: Edge of the sea at the ordinary z = -0.30.
* **ORRA-2650_PathGreen_RushMargins**: Seldom used wet path: rushes and grass close in from both verges and leave about 1.4 to 1.9 m, grass and moss grow on the crown between the ruts, water plants cover the two hollows. Ground heights and water level (z = -0.045) are those of ORRA-0150, so both can lie next to each other.
* **ORRA-2650_PathGreen_WaterSurface**: Standing water at the ordinary z = -0.045.
* **ORRA-2651_PuddleGreen_GrassEdge**: Puddle of about 1.9 x 1.3 m with a ragged edge, bays between the grass and two openings for grass islands. Its outline follows ORRA-2651_PuddleGreen_TurfRing: on that ring lift the film to z = +0.012, alone on even ground it lies at z = 0. G is the EDGE mask: opacity = 1 - G. No collision.
* **ORRA-2651_PuddleGreen_TurfRing**: Turf round a lasting puddle: wet mud in the middle, two grass islands, rushes, small water plants and a few daisy-like flowers. About 3.2 x 2.1 m, own outline, lies on even ground. The film goes in at z = +0.012. No collision needed.
* **ORRA-2652_ChuteGreen_RootLifted**: Stepped chute with a tree root grown across it: the root has lifted five slabs by 2 to 5 cm and pushed two kerb stones outwards; ferns hang from the kerbs, moss covers the slack edges of the steps. Section, joints and water level of ORRA-0152.
* **ORRA-2652_ChuteGreen_WaterSurface**: Stepped film as in ORRA-0152, 1 to 2 cm higher where the root dams it; the lifted slab edges stand out of it.
* **ORRA-2653_SpringGreen_MossGrotto**: Spring niche as a moss grotto: the water no longer jumps from the cleft but soaks through a thick curtain of moss and falls from it in threads; ferns line the wall, ivy hangs over the coping, a young tree on the mound has pushed one coping stone up and sent two roots down to the basin. Size, outlet and water level of ORRA-0153.
* **ORRA-2653_SpringGreen_WaterSurface**: Four thin threads from the moss, basin at the ordinary z = -0.06 and the outflow of ORRA-0153 in one mesh.
* **ORRA-2654_FordGreen_TussockStones**: Old crossing nobody maintains: six low boulders with worn tops and mossy sides, 15 to 20 cm apart, with sedge tussocks that have settled in the slack water before and behind them. The path crosses along Y at x = 2; ends as ORRA-0141, water at the ordinary z = -0.18, so the stones stand about 16 cm out.
* **ORRA-2654_FordGreen_WaterSurface**: Water at z = -0.18 that runs faster through the gaps between the boulders.
* **ORRA-2655_MarshGreen_SedgeCarr**: Marsh edge on its way to becoming wet woodland: eleven big sedge tussocks with dark pools between them, three young alders on the higher ground, flag and rush, floating leaves on the pools. The tussock stools carry a person, the pools between them do not hold one up. Side edges as ORRA-0155, water at the ordinary z = -0.16. Leaves and blades sit on the masked foliage slot.
* **ORRA-2655_MarshGreen_WaterSurface**: Dark, still marsh water at the ordinary z = -0.16; the tussocks are left open in the mesh. R = depth over 0.35 m.
* **ORRA-2656_GravelGreen_WillowherbBar**: Gravel bar that plants have taken: about 2.6 x 1.5 m of it stay dry, silt and turf have settled on the crown, willowherb in flower, grass and young shoots stand on it, drift has caught on the upstream nose, fine roots hold the edge on the -Y side. All four edges have the height of ORRA-0156, so the tiles can be mixed.
* **ORRA-2656_GravelGreen_WaterSurface**: Shallow, lively sheet at z = +0.035 that parts round the bar; flow +X. Tiles on all four sides with itself; the highest gravel stands out of it here and there.
* **ORRA-2657_CanalGreen_TurfBank**: Canal edge where 1.6 m of the wall has slid into the water: the stones and one coping block lie in a fan at the foot, behind them the bank has become a slope with grass, rush, flag and a young willow. Wall, coping line and joints are whole at both ends and are those of ORRA-0157, water at the ordinary z = -0.50.
* **ORRA-2657_CanalGreen_WaterSurface**: Canal sheet at the ordinary z = -0.50; it reaches into the breach and is shallow there. R = depth over 0.6 m.
* **ORRA-2658_FallGreen_FernCliff**: Waterfall overgrown: a mossy block on the lip parts the stream in two, moss cushions and big ferns cover the rock between and beside the falls, ivy hangs from the turf edge, a leaning alder holds on with four roots. Inlet as ORRA-0141 at the ordinary z = -0.18, pool at z = -3.70.
* **ORRA-2658_FallGreen_WaterSheets**: Inlet, two falls that run down close to the rock, and the pool. A little spray at (1.9, -0.6, -3.6) and (1.9, 0.7, -3.6).
* **ORRA-2659_MillraceGreen_Abandoned**: Millrace out of use for many years: the wheel is gone, one gate board has fallen and the rest hangs askew, a coping stone and part of the -Y wall lie in the pit with a young tree in the gap, silt banks carry rush and grass, ferns and ivy cover the walls. A shallow run of water is left (z = -0.47, behind the gate -0.62). Wheel axle bearings, joints and section as ORRA-0159.
* **ORRA-2659_MillraceGreen_WaterSurface**: Shallow water at z = -0.47 above the pit and -0.62 in it (the ordinary tail level), left open where the silt banks stand out.
* **ORRA-2660_WeirGreen_BreachedMossy**: Old weir that has given way in one place: two crest stones have been carried down to the toe and leave a breach 0.85 m wide, through which most of the water shoots; the block below it has tipped. Moss, ferns and sedge tussocks cover the rest of the crest, over which only a film runs. The head has sunk to z = -0.265. Stones, joints and size as ORRA-0160.
* **ORRA-2660_WeirGreen_WaterSheet**: Head pool at z = -0.265, a broken film over the mossy crest and a strong tongue through the breach, tail at the ordinary z = -1.12.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_EarthPacked_Peat | 2.0 | 2048 px | 0.46 x 0.43 x 0.44, everywhere |
| M_BM_FoamLace | 4.0 | 2048 px |  |
| M_BM_FoamWrack | 4.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GrassSoil | 2.0 | 2048 px |  |
| M_BM_GravelCompacted_ShellSand | 2.0 | 2048 px | 1.42 x 1.4 x 1.34, everywhere |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PuddleFilm | 1.0 | 1024 px |  |
| M_BM_ReedBlade | 0.5 | 512 px |  |
| M_BM_ReedBlade_Dead | 0.5 | 512 px | 1.75 x 1.3 x 1.05, everywhere |
| M_BM_ReedBlade_Kelp | 0.5 | 512 px | 0.5 x 0.36 x 0.17, everywhere |
| M_BM_ReedBlade_Redweed | 0.5 | 512 px | 0.72 x 0.3 x 0.26, everywhere |
| M_BM_ReedBlade_SeaLettuce | 0.5 | 512 px | 0.62 x 1.05 x 0.42, everywhere |
| M_BM_ReedBlade_Waterweed | 0.5 | 512 px | 0.55 x 0.82 x 0.4, everywhere |
| M_BM_ReedBlade_Weed | 0.5 | 512 px | 0.52 x 0.4 x 0.27, everywhere |
| M_BM_RiverPebbles | 2.0 | 2048 px |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_ShoreRock | 2.0 | 2048 px |  |
| M_BM_SiltDark | 1.0 | 1024 px |  |
| M_BM_SiltDark_Wet | 1.0 | 1024 px | 1.28 x 1.2 x 1.08, everywhere |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_TufaCrust | 2.0 | 2048 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |
| M_BM_WeedLine | 4.0 | 2048 px |  |
| M_BM_WetSand | 2.0 | 2048 px |  |
| M_BM_WetSilt_Dry | 2.0 | 1024 px | 1.95 x 1.86 x 1.72, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 46 passed clean, 73 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1641_StreamHigh_WaterSurface: pivot: origin is 0.039 m outside the bounds
* ORRA-1641_StreamHigh_StepDownSheet: pivot: origin is 0.040 m outside the bounds
* ORRA-1642_BendHigh_WaterSurface: pivot: origin is 0.039 m outside the bounds
* ORRA-1642_BendHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1643_DitchHigh_WaterSurface: pivot: origin is 0.138 m outside the bounds
* ORRA-1643_DitchHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1644_PondHigh_WaterSurface: pivot: origin is 0.015 m outside the bounds
* ORRA-1644_PondHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1645_CisternHigh_PoolSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1646_HarborHigh_WallSurge: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1646_HarborHigh_InnerCorner: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1647_TidePoolHigh_Awash: degenerate_triangles: 200 of 73308 triangles have (near) zero area
* ORRA-1647_TidePoolHigh_WaterSurface: pivot: origin is 0.123 m outside the bounds
* ORRA-1647_TidePoolHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1648_FoamHigh_WrackBand: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1649_SandHigh_WaterSurface: pivot: origin is 0.074 m outside the bounds
* ORRA-1649_SandHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1650_PathHigh_WaterSurface: pivot: origin is 0.029 m outside the bounds
* ORRA-1650_PathHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1651_PuddleHigh_JoinedPools: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1652_ChuteHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1653_SpringHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1654_FordHigh_AwashStones: texel_density: M_BM_RopeFibre: 0.455x the density its 0.125 m tile implies
* ORRA-1654_FordHigh_WaterSurface: pivot: origin is 0.040 m outside the bounds
* ORRA-1655_MarshHigh_WaterSurface: pivot: origin is 0.019 m outside the bounds
* ORRA-1655_MarshHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1656_GravelHigh_ScouredLag: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1656_GravelHigh_ScouredLag: seam_x: all 146 open seam vertices lie within 1 mm of the opposite edge; 1 of 1196 capped seam vertices are more than 1 mm from the opposite edge (worst 3.0 mm): ends are closed, so a visible step, not a hole
* ORRA-1656_GravelHigh_WaterSurface: pivot: origin is 0.087 m outside the bounds
* ORRA-1656_GravelHigh_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-1657_CanalHigh_WaterSurface: pivot: origin is 0.116 m outside the bounds
* ORRA-1658_FallHigh_WaterSheets: pivot: origin is 0.047 m outside the bounds
* ORRA-1659_MillraceHigh_WaterSurface: pivot: origin is 0.079 m outside the bounds
* ORRA-1660_WeirHigh_WaterSheet: pivot: origin is 0.050 m outside the bounds
* ORRA-2141_StreamLow_WaterSurface: pivot: origin is 0.367 m outside the bounds
* ORRA-2141_StreamLow_StepDownSheet: pivot: origin is 0.176 m outside the bounds
* ORRA-2142_BendLow_WaterSurface: pivot: origin is 0.368 m outside the bounds
* ORRA-2142_BendLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2143_DitchLow_WaterSurface: pivot: origin is 0.655 m outside the bounds
* ORRA-2143_DitchLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2144_PondLow_WaterSurface: pivot: origin is 0.262 m outside the bounds
* ORRA-2144_PondLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2145_CisternLow_PoolSurface: pivot: origin is 1.380 m outside the bounds
* ORRA-2145_CisternLow_PoolSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2146_HarborLow_MudEdge: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2146_HarborLow_MudApron: pivot: origin is 0.550 m outside the bounds
* ORRA-2146_HarborLow_MudApron: seam_x: all 323 open seam vertices lie within 1 mm of the opposite edge; 1 of 11 capped seam vertices are more than 1 mm from the opposite edge (worst 1.1 mm): ends are closed, so a visible step, not a hole
* ORRA-2147_TidePoolLow_Drained: degenerate_triangles: 200 of 93138 triangles have (near) zero area
* ORRA-2147_TidePoolLow_WaterSurface: pivot: origin is 0.220 m outside the bounds
* ORRA-2147_TidePoolLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2148_FoamLow_DriedLace: pivot: origin is 0.250 m outside the bounds
* ORRA-2148_FoamLow_DriedLace: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2149_SandLow_WaterSurface: pivot: origin is 0.094 m outside the bounds
* ORRA-2149_SandLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2150_PathLow_WaterSurface: pivot: origin is 0.105 m outside the bounds
* ORRA-2150_PathLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2151_PuddleLow_DryingRim: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2152_ChuteLow_WaterSurface: pivot: origin is 0.118 m outside the bounds
* ORRA-2152_ChuteLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2153_SpringLow_WaterSurface: pivot: origin is 0.022 m outside the bounds
* ORRA-2153_SpringLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2154_FordLow_WaterSurface: pivot: origin is 0.367 m outside the bounds
* ORRA-2155_MarshLow_WaterSurface: pivot: origin is 0.400 m outside the bounds
* ORRA-2155_MarshLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2156_GravelLow_BraidedBars: seam_x: all 188 open seam vertices lie within 1 mm of the opposite edge; 10 of 484 capped seam vertices are more than 1 mm from the opposite edge (worst 12.0 mm): ends are closed, so a visible step, not a hole
* ORRA-2156_GravelLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2157_CanalLow_WaterSurface: pivot: origin is 1.349 m outside the bounds
* ORRA-2158_FallLow_WaterThreads: pivot: origin is 0.370 m outside the bounds
* ORRA-2159_MillraceLow_WaterSurface: pivot: origin is 0.260 m outside the bounds
* ORRA-2159_MillraceLow_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2159_MillraceLow_WaterSurface: texel_density: M_BM_WaterfallSheet: 3.48x the density its 2.0 m tile implies
* ORRA-2160_WeirLow_WaterSheet: pivot: origin is 0.359 m outside the bounds
* ORRA-2641_StreamGreen_WaterSurface: pivot: origin is 0.176 m outside the bounds
* ORRA-2642_BendGreen_WaterSurface: pivot: origin is 0.176 m outside the bounds
* ORRA-2642_BendGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2643_DitchGreen_WaterSurface: pivot: origin is 0.631 m outside the bounds
* ORRA-2643_DitchGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2644_PondGreen_WaterSurface: pivot: origin is 0.220 m outside the bounds
* ORRA-2644_PondGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2645_CisternGreen_PoolSurface: pivot: origin is 0.569 m outside the bounds
* ORRA-2646_HarborGreen_WeedEdge: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2646_HarborGreen_WallFringe: pivot: origin is 3.025 m outside the bounds
* ORRA-2647_TidePoolGreen_KelpRim: degenerate_triangles: 200 of 107637 triangles have (near) zero area
* ORRA-2647_TidePoolGreen_WaterSurface: pivot: origin is 0.050 m outside the bounds
* ORRA-2647_TidePoolGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2648_FoamGreen_WeedLine: pivot: origin is 0.115 m outside the bounds
* ORRA-2648_FoamGreen_WeedLine: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2649_SandGreen_WaterSurface: pivot: origin is 0.295 m outside the bounds
* ORRA-2649_SandGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2650_PathGreen_WaterSurface: pivot: origin is 0.045 m outside the bounds
* ORRA-2650_PathGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2651_PuddleGreen_GrassEdge: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2652_ChuteGreen_WaterSurface: pivot: origin is 0.069 m outside the bounds
* ORRA-2652_ChuteGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2653_SpringGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2653_SpringGreen_WaterSurface: texel_density: M_BM_WaterfallSheet: 4.04x the density its 2.0 m tile implies
* ORRA-2654_FordGreen_WaterSurface: pivot: origin is 0.176 m outside the bounds
* ORRA-2655_MarshGreen_WaterSurface: pivot: origin is 0.159 m outside the bounds
* ORRA-2655_MarshGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2655_MarshGreen_WaterSurface: seam_x: 1 of 117 open seam vertices are more than 1 mm from the opposite edge (worst 39.7 mm)
* ORRA-2656_GravelGreen_WillowherbBar: seam_y: all 140 open seam vertices lie within 1 mm of the opposite edge; 7 of 765 capped seam vertices are more than 1 mm from the opposite edge (worst 9.4 mm): ends are closed, so a visible step, not a hole
* ORRA-2656_GravelGreen_WaterSurface: pivot: origin is 0.030 m outside the bounds
* ORRA-2656_GravelGreen_WaterSurface: uv_layer: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']
* ORRA-2657_CanalGreen_WaterSurface: pivot: origin is 0.499 m outside the bounds
* ORRA-2658_FallGreen_WaterSheets: pivot: origin is 0.179 m outside the bounds
* ORRA-2659_MillraceGreen_WaterSurface: pivot: origin is 0.470 m outside the bounds
* ORRA-2660_WeirGreen_BreachedMossy: seam_x: 4 of 874 open seam vertices are more than 1 mm from the opposite edge (worst 37.6 mm); all 23 capped seam vertices lie within 1 mm of the opposite edge
* ORRA-2660_WeirGreen_WaterSheet: pivot: origin is 0.265 m outside the bounds
* ORRA-2660_WeirGreen_WaterSheet: seam_x: 2 of 258 open seam vertices are more than 1 mm from the opposite edge (worst 40.9 mm)

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each piece with its water, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The plain ground round a piece is a stand-in.
The `_assembly_*.png` pictures place the finished meshes together with pieces of Batches 003, 007 and 046; hills, flat ground and far water are stand-ins.

## Water in Unreal
The water materials are described in `WATER_IN_UNREAL.md`. Short version: Single Layer Water for `M_BM_WaterSurface`, translucent for `M_BM_WaterfallSheet`, `M_BM_FoamEdge` and `M_BM_PuddleFilm`; pan the maps along U; use G for foam, R for colour and opacity.
Splash and mist are not meshes: add Niagara at the feet of `1652`, `1653`, `1658`, `1660`, `2658` and `2660`.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 119 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`): 119 files, no failure; 73 files carry a notice (pivot outside the body, on purpose (52), uv layer (44), seam x (6), degenerate triangles (3), texture finer or coarser than the nominal tile on a small part (3), seam y (1))
* **Faces:** all 119 meshes face outwards; no surface is turned inside out.
* **Joints:** `joints.json` lists every joint that was measured against Batch_003, `validation/joints.txt` the results.
* **Walking:** 20 of 20 tested pieces (paths, fords, steps, quay and canal edges) can be reached and crossed. The check knows no slope limit and does not know wading. This is a geometry test in Blender, not a run in Unreal.

## Known weak points
* **Nothing has been seen in Unreal.** The look of the water in the pictures is a Blender material.
* **Heavy pieces:** the heaviest are `2645_CisternGreen_Basin` with 180,645, `1656_GravelHigh_ScouredLag` with 168,762 and `1645_CisternHigh_Basin` with 166,296 triangles. They are meant for Nanite; without it they need LODs.
* **The surface does not move by itself.** Rings round stones, standing rollers, jets and swell are frozen shapes; the material and the actor have to move.
* **States do not blend.** A piece shows one state; there is no morph from high to low water. Swap the pieces while nobody looks, or keep one state per place.
* **Collision of beds is simplified:** flat steps and boxes instead of every stone. Reeds, grass, weed, ferns, roots, small stones and water have none.
* **Back sides:** falls, springs and canal walls are open behind and go into the ground.
* **Gate, float, chains and flood boards** are part of their meshes and do not move; only the gate leaf of `2159` is a loose piece.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2642_BendGreen_UndercutRoots`, `2649_SandGreen_DuneEdge` and `2656_GravelGreen_WillowherbBar`: the fine roots at the washed edge now begin in the earth or on a thicker root; before, many began several centimetres in the air. In `2642` the shoots grow out of the stool and the sawn stems are closed with end grain; its highest shoot is 7 cm lower. Origin, footprint, connection points, collision and material names are unchanged.
