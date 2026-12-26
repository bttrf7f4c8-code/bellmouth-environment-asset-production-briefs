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
