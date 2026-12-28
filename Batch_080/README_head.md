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
