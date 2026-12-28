# Batch_080 - Details the concept pictures still lacked

Batch_079 put the twelve concept pictures together as layouts. Side by side with the pictures a list of missing things was left. This folder holds **41 meshes** from that list, and eleven of the twelve layouts once more with these pieces in place (the spring stays as it is in Batch_079).

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Clay-tiled roofs for the construction kit
Same grid, rafters and pivots as the shingled pieces, so you can exchange them one for one in a level (Replace Selected Actors):

| New piece | Takes the place of |
|---|---|
| `0231_RoofPanel_ClayTile_2m` | `0231_RoofPanel_2m` |
| `0231_EaveExtension_ClayTile_2m` | `0231_EaveExtension_2m` |
| `1231_EaveExtension_ClayTileVeranda_4m` | `1231_EaveExtension_Veranda_4m` |
| `0231_RoofVerge_ClayTile_Left`, `_LeftEave`, `_Right`, `_RightEave` | the same names without `ClayTile` |
| `0232_RidgeJoint_ClayTile_2m`, `_End` | `0232_RidgeJoint_2m`, `_End` |

Timber, brackets and gutter are the ones of the shingled pieces; the tiles, the mortar and the ridge are new.

## 2. Brick walls for the construction kit
Storey panels of 2.00 x 3.00 m, 0.20 m thick, on the grid of `0225_FullWall_2m`: brick, timber and stone panels can stand in one house.

* `0225_BrickWall_2m`, `0227_BrickWindowWall_2m` (opening 1.00 x 1.30 m), `0228_BrickDoorwayWall_2m` (opening 1.12 x 2.24 m): the openings are the usual ones, so the frames, leaves and shutters of the library fit.
* `0225_BrickWall_PlasterRemains_2m`, `0227_BrickWindowWall_PlasterRemains_2m`: the same with the last of the lime plaster, a skin 12 mm thick with broken edges.
* `0225_BrickWall_CornerQuoins`: limestone corner stones for one storey. They cover the joint at a corner.
* `0229_BrickGable_LeftHalf_2m`, `_RightHalf_2m`, and `0229_GablePanel_RightHalf_2m`: the boarded gable of Batch_018 had only a left half and had to be mirrored by scale; now there is a right half.

## 3. Garden
* `0215_GardenGate_BracedLeaf_Green` and `0215_GardenGate_PostPair_Green`: same origin and yaw. Turn only the leaf to open it. The ledges and braces are on its back.
* `0194_Lavender_MoundFullBloom`, `1702_LavenderHedge_FullBloom2m`: lavender at its height.
* `0102_FlagPath_CurveR4_22`: bend for the 2 m flag path, 22.5 degrees, radius 4.0 m. It is **not** used in the garden layout, because the rill there runs straight beside the path.

## 4. Water
* `1260_PumpHall_WeirFullFlow`: origin and yaw of `1260_PumpHall_WeirBay`.
* `1241_WashFountain_TapStream`: pivot at the mouth of a tap of `1241_WashFountain_TwinBasin6m`; `0241_WallSpout_Stream72cm`: a longer fall for a wall spout.
* `1124_ShoreRocks_Group_Surf`, `1137_ShoreRocks_Skerry_Surf`: white water round the shore rocks of Batch_079, origin of the rock. The swell comes from -Y of the rock.

All of them are still shapes for a water material that moves its pattern along the UV.

## 5. Birds and woods
* `0421_Gull_Standing`, `_Resting`, `_Gliding`: a gull of no particular real species, static, not skinned.
* `1162_FarTrees_LeafyGroup`, `1162_FarTrees_LeafySlope60m`: woods for the middle distance, from about 60 m and 100 m. Not for close views: the leaves are large sprays.

## 6. Runway, bridge lodge, still life
* `1412_Runway_SlabTarredJoints`, `1412_Runway_SlabPatched`: same size and pivot as `1412_Runway_SlabPlain`.
* `1117_PipeBridge_Long_ValveLodge`: stone lodge for the landing of the long pipe bridge. Door and shutter are closed for good, there is no room inside. Link `lamp` takes `0756_BulkheadLamp_RoundCage`, link `pipe` the copper pipes of Batch_077.
* `0311_SeatCushion_MadderRed`, `0311_SeatPad_MadderRed`, `0293_GlazedBowl_Quinces`, `0300_ZincPail_WashCloth`, `0300_StoneBlock_LinenCloth`.

## 7. The layouts
Eleven layouts of Batch_079 once more, with the pieces of this batch in place and some cameras moved closer to the concept pictures. Each folder `validation/scenes/<name>/` holds `placements.csv` (Unreal values), `layout.json` and the overlap check. Import the batches in the list first. The ground in the pictures is a stand-in (`ground.json`), not a mesh for the game. Triangles are the sum of all placed pieces in millions, without levels of detail.

| Layout | Pieces | Different meshes | Million triangles | From batches | What still differs from the concept picture |
|---|---|---|---|---|---|
| `harbour` | 103 | 57 | 3.1 | 004 005 010 014 019 029 044 056 063 069 070 076 077 079 080 | the trawler has its wheelhouse further aft and a red bottom; the ship hall is closed at its sides, in the picture it is green glass; the town is smaller and the trees on the hills are round lumps; the copper pipe and the awning at the left are not in view |
| `garden` | 260 | 68 | 8.3 | 001 002 005 007 008 009 012 018 019 025 026 030 031 033 072 074 076 077 079 080 | the path is straight, in the picture it curves; the upper floor has two windows with louvred leaves instead of one long louvred front; the veranda is smaller; hills and sea at the left are hidden behind trees; no cloth on the table |
| `kitchen` | 233 | 57 | 11.5 | 002 005 007 012 018 019 026 028 030 031 034 044 050 058 072 074 075 077 079 080 | the bell on its headland is smaller and farther away; the houses below the window stand closer; a knitted jacket hangs on the chair in place of the coat; no net on the balcony rail in view |
| `street` | 159 | 61 | 3.2 | 005 008 009 010 015 018 019 023 024 026 029 044 072 074 076 077 080 | the trough lies in shade, so its water hardly shows; the tram is half hidden behind the arcade; only a narrow awning over the counter, no cloth over the whole pavement; no stairs beside the shop; the paving is small dark setts instead of large pale ones; the glass hall at the end is lower and the sea behind it is not visible |
| `river` | 654 | 32 | 39.3 | 002 003 007 024 027 030 031 052 053 074 076 079 | no new piece here, but now seen from under the arch as in the picture; the water is still and hides its bed; the shingle bank, the flood arch and the round bronze door lie outside this view; fewer reeds in front |
| `pumphall` | 60 | 16 | 1.2 | 023 076 080 | the glass still scatters light, so coast and sea show only as shadows; the basins are narrower; the lamps are white and bare, not green and caged |
| `market` | 124 | 30 | 6.6 | 002 007 009 013 014 030 056 072 074 076 080 | there are people in front of everything in the picture, here the stall is empty; the ice looks like flakes; the pier is lower and has close rails instead of tall piles with braces; the bicycles on it are too far away to see; no beach with gulls between stall and pier |
| `engine` | 110 | 41 | 4.6 | 004 014 015 019 021 023 024 044 069 073 074 076 077 079 080 | the town stands denser and hides more of the hill; no nets and awnings on the houses at the left; the water from the outfall pipe hardly shows |
| `farm` | 387 | 47 | 18.0 | 002 007 009 013 015 025 026 027 030 031 060 072 074 076 077 079 080 | the water in the channel hardly shows from this height; the town stands on its hill behind the bridges and hides the sea; the stone bridge has one arch in view, not two; the tree at the left is an older orchard tree with other fruit |
| `airfield` | 494 | 43 | 21.5 | 002 007 009 025 030 070 071 074 076 077 079 080 | the river is hidden behind the field wall and the trees; the town is one dense block and hides the sea; the aeroplane stands with its nose to the runway |
| `gorge` | 1039 | 65 | 69.5 | 007 023 030 031 033 052 073 076 077 078 080 | the bridge crosses the gorge at a right angle, in the picture it runs almost along it; more bare rock and ground between the trees; the river is almost hidden |

`spring` had nothing to add; use the one of Batch_079. People and animals of the pictures are missing in all of them: characters are not part of this library.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0421_Gull_Standing | companion | 0.54 x 0.16 x 0.35 | one-off | 39,556 | 1 | between the feet at ground level, looking along +X |
| ORRA-0421_Gull_Resting | companion | 0.5 x 0.16 x 0.2 | one-off | 33,412 | 1 | under the body on the ground, looking along +X |
| ORRA-0421_Gull_Gliding | companion | 0.55 x 1.41 x 0.18 | one-off | 61,488 | 1 | centre of the body, looking along +X, wings along Y |
| ORRA-1260_PumpHall_WeirFullFlow | companion | 3.73 x 1.52 x 0.67 | 4 x 0 x 0 | 22,336 | 0 | same origin as ORRA-1260_PumpHall_WeirBay (basin edge at the start of the bay) |
| ORRA-1241_WashFountain_TapStream | companion | 0.34 x 0.34 x 0.31 | one-off | 2,476 | 0 | mouth of the tap |
| ORRA-0241_WallSpout_Stream72cm | companion | 0.6 x 0.67 x 0.78 | one-off | 3,800 | 0 | mouth of the spout, water leaving along -Y |
| ORRA-1124_ShoreRocks_Group_Surf | companion | 10.41 x 6.58 x 0.48 | one-off | 16,322 | 0 | same origin as ORRA-1124_ShoreRocks_Group |
| ORRA-1137_ShoreRocks_Skerry_Surf | companion | 14.43 x 5.61 x 0.53 | one-off | 21,046 | 0 | same origin as ORRA-1137_ShoreRocks_Skerry |
| ORRA-0215_GardenGate_BracedLeaf_Green | companion | 1.14 x 0.11 x 1.78 | one-off | 14,164 | 1 | hinge axis at the ground, the leaf runs along +X, front towards -Y |
| ORRA-0215_GardenGate_PostPair_Green | companion | 1.47 x 0.31 x 2.39 | one-off | 4,848 | 3 | hinge axis of the leaf at the ground, posts along X, front towards -Y |
| ORRA-0102_FlagPath_CurveR4_22 | companion | 1.91 x 2.23 x 0.11 | one-off | 12,532 | 2 | middle of the start edge, z = 0 at the walking surface, path towards +X, bend to the left (+Y) |
| ORRA-0231_RoofPanel_ClayTile_2m | companion | 2.04 x 2.13 x 1.65 | 2 x 2 x 1.5 | 4,112 | 1 | outer edge of the wall head, left end |
| ORRA-0231_EaveExtension_ClayTile_2m | companion | 2.03 x 0.93 x 1.11 | 2 x 0 x 0 | 3,198 | 1 | outer edge of the wall head, left end |
| ORRA-1231_EaveExtension_ClayTileVeranda_4m | companion | 4.03 x 1.5 x 1.73 | 4 x 0 x 0 | 10,716 | 4 | outer edge of the wall head, left end |
| ORRA-0231_RoofVerge_ClayTile_Left | companion | 0.54 x 2.15 x 1.68 | 0 x 2 x 1.5 | 1,934 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0231_RoofVerge_ClayTile_LeftEave | companion | 0.53 x 0.65 x 0.55 | 0 x 0 x 0 | 764 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0231_RoofVerge_ClayTile_Right | companion | 0.54 x 2.15 x 1.68 | 0 x 2 x 1.5 | 1,934 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0231_RoofVerge_ClayTile_RightEave | companion | 0.54 x 0.65 x 0.55 | 0 x 0 x 0 | 836 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0232_RidgeJoint_ClayTile_2m | companion | 2.03 x 0.31 x 0.56 | 2 x 0 x 0 | 3,162 | 1 | ridge line where the undersides of both roof planes meet |
| ORRA-0232_RidgeJoint_ClayTile_End | companion | 0.37 x 0.7 x 0.95 | one-off | 645 | 1 | ridge line at the gable wall |
| ORRA-1162_FarTrees_LeafyGroup | companion | 23.74 x 22.36 x 13.16 | one-off | 76,001 | 9 | middle of the group at ground level |
| ORRA-1162_FarTrees_LeafySlope60m | companion | 68.38 x 29.64 x 21.18 | one-off | 105,065 | 0 | foot of the slope, middle of the front row at ground level; the ground rises 1 : 2 towards +Y |
| ORRA-1412_Runway_SlabTarredJoints | companion | 4.98 x 4.98 x 0.23 | 5 x 5 x 0 | 3,559 | 1 | middle of the start edge, z = 0 at the running surface, runway along +X |
| ORRA-1412_Runway_SlabPatched | companion | 4.98 x 4.98 x 0.23 | 5 x 5 x 0 | 2,185 | 1 | middle of the start edge, z = 0 at the running surface, runway along +X |
| ORRA-1117_PipeBridge_Long_ValveLodge | companion | 3.11 x 2.96 x 6.37 | one-off | 66,400 | 4 | middle of the tower at ground level; shutter towards -Y, door towards -X |
| ORRA-0311_SeatCushion_MadderRed | companion | 0.46 x 0.45 x 0.14 | one-off | 5,546 | 1 | middle of the underside |
| ORRA-0311_SeatPad_MadderRed | companion | 1.25 x 0.47 x 0.45 | one-off | 15,724 | 2 | middle of the underside, back towards +Y |
| ORRA-0293_GlazedBowl_Quinces | companion | 0.34 x 0.34 x 0.21 | one-off | 14,718 | 2 | middle of the foot ring |
| ORRA-0300_ZincPail_WashCloth | companion | 0.33 x 0.35 x 0.29 | one-off | 4,026 | 1 | middle of the base |
| ORRA-0300_StoneBlock_LinenCloth | companion | 1.42 x 0.8 x 0.64 | one-off | 34,940 | 1 | middle of the block at floor level |
| ORRA-0225_BrickWall_2m | companion | 2 x 0.23 x 3 | 2 x 0 x 3 | 542 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0227_BrickWindowWall_2m | companion | 2 x 0.28 x 3 | 2 x 0 x 3 | 1,296 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0225_BrickWall_PlasterRemains_2m | companion | 2 x 0.23 x 3 | 2 x 0 x 3 | 17,206 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0227_BrickWindowWall_PlasterRemains_2m | companion | 2 x 0.28 x 3 | 2 x 0 x 3 | 13,429 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0225_BrickWall_CornerQuoins | companion | 0.52 x 0.52 x 3 | 0 x 0 x 3 | 1,188 | 1 | outer edge of the corner, floor level; walls run along +X and +Y |
| ORRA-0228_BrickDoorwayWall_2m | companion | 2 x 0.25 x 3.09 | 2 x 0 x 3 | 1,228 | 3 | outer wall face on the grid line, left end, floor level |
| ORRA-0229_BrickGable_LeftHalf_2m | companion | 2 x 0.2 x 1.49 | 2 x 0 x 1.5 | 90 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-0229_BrickGable_RightHalf_2m | companion | 2 x 0.2 x 1.49 | 2 x 0 x 1.5 | 90 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-0229_GablePanel_RightHalf_2m | companion | 2.07 x 0.19 x 1.58 | 2 x 0 x 1.5 | 1,250 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-0194_Lavender_MoundFullBloom | companion | 1.38 x 1.38 x 0.77 | one-off | 51,216 | 0 | middle of the plant at ground level |
| ORRA-1702_LavenderHedge_FullBloom2m | companion | 2.87 x 1.38 x 0.8 | 2 x 0 x 0 | 138,028 | 0 | start of the row on the path side, at ground level (the row runs along +X, 0.9 m deep) |

### Notes per asset

* **ORRA-0421_Gull_Standing**: A gull of no particular real species. Not skinned; the joint positions for a rig are in the generator (dt_gull.py).
* **ORRA-0421_Gull_Resting**: A gull of no particular real species. Not skinned; the joint positions for a rig are in the generator (dt_gull.py).
* **ORRA-0421_Gull_Gliding**: A gull of no particular real species. Not skinned; the joint positions for a rig are in the generator (dt_gull.py).
* **ORRA-1260_PumpHall_WeirFullFlow**: Full flow over one weir of the pump hall: torn sheet, strands and the white ridge where it strikes the basin (water at -0.45). It hangs in front of the plain sheet that is part of the bay; that slot (M_BM_FallingWater) may stay or be hidden. Set one per bay and mirror nothing: the opposite side takes the same piece turned by 180 degrees. Add spray with Niagara along the foot.
* **ORRA-1241_WashFountain_TapStream**: Running tap over the wash trough ORRA-1241 (mouth 0.29 m above the water): the stream narrows and twists, rings and foam below it.
* **ORRA-0241_WallSpout_Stream72cm**: Stream from a wall spout or an open 38 mm pipe, falling 0.72 m and landing 0.37 m in front of the mouth. Scale in Z only up to about 15 percent; the landing point stays.
* **ORRA-1124_ShoreRocks_Group_Surf**: Surf round ORRA-1124_ShoreRocks_Group: white water on the side of the swell (-Y), lace in the lee, drops above the edge. It lies on the sea surface and dips under it at its outer rim; the inner rim goes into the rock. Pan the ripple normal, not the mesh.
* **ORRA-1137_ShoreRocks_Skerry_Surf**: Surf round ORRA-1137_ShoreRocks_Skerry: white water on the side of the swell (-Y), lace in the lee, drops above the edge. It lies on the sea surface and dips under it at its outer rim; the inner rim goes into the rock. Pan the ripple normal, not the mesh.
* **ORRA-0215_GardenGate_BracedLeaf_Green**: Garden gate leaf of eight boards, 1.06 x 1.78 m, dark green paint, three ledges and two braces on the back, two long strap hinges, ring handle and latch. Turn it about its origin to open it. Fits ORRA-0215_GardenGate_PostPair_Green.
* **ORRA-0215_GardenGate_PostPair_Green**: Posts for ORRA-0215_GardenGate_BracedLeaf_Green: 1.10 m clear, 2.04 m high with turned caps, stone threshold. Same origin and turn as the closed leaf. The posts go 0.35 m into the ground.
* **ORRA-0102_FlagPath_CurveR4_22**: Gentle bend of the 2 m flag path: 22.5 degrees at 4.0 m radius of the middle line, 1.571 m long. Four pieces make a right angle. For a bend to the right set the piece the other way round. Joins ORRA-0102_FlagPath_A and _B (their edges at x = -1 and +1) and the wedge pieces.
* **ORRA-0231_RoofPanel_ClayTile_2m**: Clay-tiled roof panel over one grid square: 2.00 m along the eave, 2.00 m of depth, 1.50 m of rise. Rafters and boarding as in RoofPanel_2m. The other side of the roof is the same piece turned by 180 degrees.
* **ORRA-0231_EaveExtension_ClayTile_2m**: Carries a clay-tiled roof 0.50 m out over the wall: rafter tails, eave board, two curved struts, mortar under the lowest course of tiles. Fits RoofPanel_ClayTile_2m, place as EaveExtension_2m.
* **ORRA-1231_EaveExtension_ClayTileVeranda_4m**: Clay-tiled deep eave for a shop front or a veranda: carries the roof 1.00 m out over 4.00 m of wall on three arms with big curved struts, copper gutter along the edge. Brackets reach 1.42 m down the wall; free height below the arms 2.4 m on a 3 m storey. The gutter has the section of the rainwater set in Batch_020, so its outlets and end caps fit.
* **ORRA-0231_RoofVerge_ClayTile_Left**: Overhang of a clay-tiled roof beside its left end, 0.25 m, with barge board and a mortar edge. Place as RoofVerge_Left.
* **ORRA-0231_RoofVerge_ClayTile_LeftEave**: Lower end of the left overhang of a clay-tiled roof. Place as RoofVerge_LeftEave.
* **ORRA-0231_RoofVerge_ClayTile_Right**: Overhang of a clay-tiled roof beside its right end, 0.25 m, with barge board and a mortar edge. Place as RoofVerge_Right.
* **ORRA-0231_RoofVerge_ClayTile_RightEave**: Lower end of the right overhang of a clay-tiled roof. Place as RoofVerge_RightEave.
* **ORRA-0232_RidgeJoint_ClayTile_2m**: Ridge of a clay-tiled roof: ridge beam with a pegged halved joint under the rafters, mortar between the decks, half-round ridge tiles bedded in mortar. Same place as RidgeJoint_2m: 1.50 m above the wall head for a house 4 m deep.
* **ORRA-0232_RidgeJoint_ClayTile_End**: Left end of a clay-tiled ridge over the gable overhang: ridge tile, crossing barge boards and a post with a turned knob. Turn it by 180 degrees for the right end.
* **ORRA-1162_FarTrees_LeafyGroup**: Nine oaks in a loose group 26 m across, for the middle distance from about 60 m: open leafy outline, sprays of three leaves, shaded leaves inside. Takes the place of ORRA-1162_FarTrees_BroadGroup where that looks too round. Trunks go 0.6 m into the ground.
* **ORRA-1162_FarTrees_LeafySlope60m**: Wooded slope: 27 trees in three rows, 60 m long, 16 m deep, on ground that rises 8 m. For valley sides beyond about 100 m. No collision.
* **ORRA-1412_Runway_SlabTarredJoints**: Runway slabs with tar poured into the joints and over three cracks. Nothing stands higher than 6 mm.
* **ORRA-1412_Runway_SlabPatched**: Runway slabs with a rolled tar patch, a corner poured anew in paler concrete and one tarred joint. Nothing stands higher than 9 mm.
* **ORRA-1117_PipeBridge_Long_ValveLodge**: Valve lodge, 2.94 x 2.94 m at the foot, 5.9 m high. Walls lean in by 0.22 m on every side. The shutter and the door are closed and do not open: there is no room inside. Beside the shutter there is room for ORRA-0756_BulkheadLamp_RoundCage and the copper wall pipes of Batch_077 (connection points 'lamp' and 'pipe'; the wall there leans back by 2.6 degrees).
* **ORRA-0311_SeatCushion_MadderRed**: Stuffed seat cushion of madder-red linen with a corded seam, 0.46 x 0.44 x 0.13 m. For chairs and the window seat of the kitchen picture.
* **ORRA-0311_SeatPad_MadderRed**: Seat pad 1.24 x 0.46 m, tufted, with a loose cushion that leans against the wall behind it (wall plane at y = 0.24). Red linen of the kitchen picture.
* **ORRA-0293_GlazedBowl_Quinces**: Glazed bowl 0.34 m across with nine ripe quinces, two of them still with their leaves.
* **ORRA-0300_ZincPail_WashCloth**: Zinc pail of ten litres with a turned grip on the bail, a wash cloth hung over the rim. Empty; put ORRA water in at 0.20 m if it is to be full.
* **ORRA-0300_StoneBlock_LinenCloth**: Dressed limestone block, 1.30 x 0.62 x 0.56 m, with a heavy linen cloth thrown over its front right corner, as on the walkway of the pump-hall picture. The block goes 6 cm into the floor.
* **ORRA-0225_BrickWall_2m**: Brick storey for the 2 m wall kit: 3.00 m high, 0.20 m thick, limestone string course at the foot, plastered inside. Outer face, pivot and grid as ORRA-0225_FullWall_2m, so timber, stone and brick panels can be mixed. Cover corners with ORRA-0225_BrickWall_CornerQuoins.
* **ORRA-0227_BrickWindowWall_2m**: Brick storey with a window opening 1.00 x 1.30 m, the same opening as ORRA-0227_WindowWall_2m: the frames, leaves and shutters of 0053 and 0054 fit. Flat arch of standing bricks, limestone sill.
* **ORRA-0225_BrickWall_PlasterRemains_2m**: As ORRA-0225_BrickWall_2m, with the last of its lime plaster. The broken edges run through from its right to its left side, so several of these panels can stand side by side.
* **ORRA-0227_BrickWindowWall_PlasterRemains_2m**: As ORRA-0227_BrickWindowWall_2m, with the last of its lime plaster: a skin 12 mm thick with broken edges, the bricks show in between. The edges of the plaster meet those of ORRA-0225_BrickWall_PlasterRemains_2m only by chance: put a quoin strip, a downpipe or a climber between two of them if the change shows.
* **ORRA-0225_BrickWall_CornerQuoins**: Long and short limestone corner stones, one storey, 26 mm proud of the brick faces, with the corner stone of the string course. Stands over the corner of two brick panels; turn it by 90 degrees for the other corners.
* **ORRA-0228_BrickDoorwayWall_2m**: Brick storey with a doorway of 1.12 x 2.24 m, the same opening as ORRA-0228_DoorwayWall_2m: it takes the frame and leaf of ORRA-0041. Flat arch of standing bricks, worn limestone threshold, string course on both sides.
* **ORRA-0229_BrickGable_LeftHalf_2m**: Left half of a brick gable, 2.00 m long and 1.50 m high, slope 3 : 4 as all roofs of this kit, plastered inside. Two halves close a house 4 m deep. The brick courses run on from the panel below.
* **ORRA-0229_BrickGable_RightHalf_2m**: Right half of a brick gable, 2.00 m long and 1.50 m high, slope 3 : 4 as all roofs of this kit, plastered inside. Goes beside ORRA-0229_BrickGable_LeftHalf_2m.
* **ORRA-0229_GablePanel_RightHalf_2m**: Right half of the boarded gable. ORRA-0229_GablePanel_2m is the left half only and had to be mirrored by scale; use this piece instead.
* **ORRA-0194_Lavender_MoundFullBloom**: Lavender mound in full bloom, 1.2 m wide and 0.75 m high: 380 long flower spikes that close to a violet cushion. For the garden of the concept picture; keep ORRA-0194_LavenderClump_InFlower for the time before and after.
* **ORRA-1702_LavenderHedge_FullBloom2m**: Two metres of lavender hedge in full bloom, four plants with 1040 flower spikes. Repeat every 2 m; the ends grow into each other. Leans out 0.15 m over the edge of the path.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_Eyes | 0.02 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoliageAtlas_LavenderBlue | 1.0 | 2048 px | 1.12 x 1.42 x 2.35, everywhere |
| M_BM_GlazedCream_GlazeSage | 0.5 | 1024 px | 0.5 x 0.64 x 0.52, everywhere |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_QuinceSkin | 0.12 | 1024 px |  |
| M_BM_RunwayConcrete | 2.0 | 1024 px |  |
| M_BM_RunwayConcrete_Fresh | 2.0 | 1024 px | 1.28 x 1.24 x 1.18, everywhere |
| M_BM_RunwayConcrete_Tar | 2.0 | 1024 px | 0.17 x 0.16 x 0.16, everywhere |
| M_BM_SkinGullGliding | 1.5148 | 1024 px |  |
| M_BM_SkinGullResting | 0.5907 | 1024 px |  |
| M_BM_SkinGullStanding | 0.7022 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WashLinen | 0.4 | 1024 px |  |
| M_BM_WashLinen_Madder | 0.4 | 1024 px | 0.2 x 0.034 x 0.03, everywhere |
| M_BM_WashLinen_MadderCord | 0.4 | 1024 px | 0.13 x 0.024 x 0.021, everywhere |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |
| M_BM_ZincSheet | 0.5 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 39 passed clean, 2 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1260_PumpHall_WeirFullFlow: pivot: origin is 0.135 m outside the bounds
* ORRA-1117_PipeBridge_Long_ValveLodge: degenerate_triangles: 16 of 66400 triangles have (near) zero area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.


## Materials to set up by hand
* `M_BM_WaterSurface` and `M_BM_WaterfallSheet` are **water shaders**, as in Batch_033: the vertex colour carries depth (R), foam (G) and speed (B); the manifest names the helper maps. Without movement the falls look like corrugated sheet.
* `M_BM_FoliageAtlas` with its tints and the other leaf materials are **opaque and two-sided**: the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* Materials with a tint in their name use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`. Some layouts tint a material further (`view.tint` in their `layout.json`): use a material instance.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. Water is shown together with the piece it belongs to. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 41 files, 39 without a remark, 2 with a notice, no failure. The notices: the origin of `1260_PumpHall_WeirFullFlow` lies 0.14 m outside its body, on purpose, because it shares the origin of the basin it belongs to; on `1117_PipeBridge_Long_ValveLodge` 16 of 66 400 triangles have almost no area.
* **Direction of the faces:** 41 of 41 as meant.
* **Faces in the same plane:** none.
* **Looking in from outside:** 31 of 41 closed. The eight clay-tile pieces (0.4 to 1.5 % of the view rays) are open at the upper ends of their tiles, where the next course or the ridge covers them. The two walls with remains of plaster (0.7 %) are open along the upper edge of the 12 mm plaster skin, which the next storey covers.
* **Wrong corners in flat faces:** none. **Grain across the wood:** 10 long boards looked at, none across.
* **Overlaps in the layouts (corrected after delivery):** this line used to say that no two pieces stand in each other by accident. **That was wrong.** The check had been told that every overlap was meant. Looked at again on the visible meshes, 33 pairs overlap that should not (engine 1, farm 2, garden 14, gorge 1, harbour 1, kitchen 1, market 4, pumphall 2, street 7), by 3 to 39 cm. Most are garden paving; the ones you would notice are two street houses, boulders in the trestle bridge, a crate in a clay pot and a gull inside a boulder. The list is `validation/layout_overlaps.json`. The meshes are not affected. **Use the layouts of Batch_082 instead; they are corrected.**
* **Corrected after delivery:** in the `farm` layout the two copper wall pipes (`0247_WallPipe`) ran down into the ground; now they go up the wall. The farm pictures still show the old position; Batch_082 has the layout with new pictures.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are still not the concept pictures.** The table in section 7 says where each one differs.
* `1162_FarTrees_...` are for the distance: from close by the leaves are far too large.
* `1117_PipeBridge_Long_ValveLodge` has no inside, its door and shutter do not open.
* **Colours in the pictures:** the sun of the layouts is a strong orange. It turns dark green in direct light into khaki. Some layouts therefore tint the louvred screens and the shop front (`view.tint`). The hull of the trawler also keeps only 22 % of its gloss (`shine`; in Unreal *Specular*): its paint is almost black, and in this sun one would see the gloss only. With the light of the game this may not be needed: judge the plain materials there first.
* The gulls have no skeleton. For flocks that move you need an animated version.
* `0225_BrickWall_CornerQuoins` covers the corner of two brick walls on the outside only.
* Clay tiles, turf and trees are used by the hundred. There are no light versions yet, and nobody has measured what they cost in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository, Batch_079 included (its sky, and its rocks for the pictures of the surf).

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0225_BrickWall_2m`, `0225_BrickWall_PlasterRemains_2m`, `0225_BrickWall_CornerQuoins`, `0227_BrickWindowWall_2m`, `0227_BrickWindowWall_PlasterRemains_2m` and `0228_BrickDoorwayWall_2m`: the top of the wall now ends at 2.993 m like the other walls of the kit; before, it lay exactly in the plane of the floor boards at 3.000 m and flickered. Origin, connection points, collision and material names are unchanged.
* `0231_EaveExtension_ClayTile_2m`, the four `0231_RoofVerge_ClayTile` pieces and `1231_EaveExtension_ClayTileVeranda_4m`: the clay tiles at eave and verge now have undersides and side faces; before, one looked through them from the street. Origin, size, connection points, collision and material names are unchanged.
* The four `0231_RoofVerge_ClayTile` pieces: the mortar along the gable now follows the underside of each tile; before, it came up through the tiles as a pale line. Origin, size, connection points, collision and material names are unchanged.
