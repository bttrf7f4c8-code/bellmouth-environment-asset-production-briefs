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
