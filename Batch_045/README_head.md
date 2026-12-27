# Batch_045 - Roofs, rainwater, balconies, galleries and stairs: courtyard, salt side, repaired

Catalog rows **ORRA-1521 to 1540** (variant V4, sheltered courtyard), **ORRA-2021 to 2040** (V5, salt-exposed with drainage) and **ORRA-2521 to 2540** (V6, repaired and
weathered), all `P2_Map_Variation`: 60 assets, each with its own mesh, and 21 companion pieces (ends, corners, outlets, leaves), 81 meshes. They belong to the families of
`ORRA-0021` to `0040` (Batch_008) and their narrow and wide sisters in Batch_020.

Every piece has its own structure or its own place in the building: roofs that fall into a yard, roofs without an edge for the wind, roofs that were cut open and mended.
None is a recoloured or scaled copy of an earlier one.

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Same axes as Batch_008 and Batch_020. Roofs: x runs along the eave, y = 0 is the front wall face, y grows inwards, **z = 0 is the wall head**. Balconies, galleries and
  stairs: wall face at y = 0, street or yard side -Y (Unreal: +Y), z = 0 is the finished floor, the street lies at z = -0.15. Upper floor 3.0 m above the lower one.
* **Repeating bays** join end to end along +X: 4 m for 1521, 1522, 1524, 1525, 1537, 2021, 2022, 2024, 2025, 2026, 2037, 2521, 2522, 2524, 2525, 2526, 2537; 3 m for 1523 mid;
  2 m for 1526 straight, 1527, 1528, 2027, 2028, 2527, 2528.
* **Mirror or turn?** Ends whose front and back differ (1521, 2521, all galleries, gutters) need scale X = -1 on the right-hand side. Ends of symmetrical roofs (2021, 2023, 2026,
  2523) are turned by 180 degrees about Z. The notes in `manifest.json` say which.
* **Mixing with older pieces.** 2021 and 2521 share ridge height and truss line with 0021; 2023 and 2523 continue the 4 m bays of 0023; 2522 sits between bays of 0022; 2037 and 2537
  stand in a row with 0037; 1538, 2038 and 2538 go between two posts 2 m apart (point `screen` of 0037, 2 m gap). 2033, 2034, 2533, 2534 and the ridges 2027 and 2527 fit every
  38 degree roof.
* **Gutters.** All use the axis of 0028, 68 mm in front of the fascia. Clay (1528), cast iron (2028) and the spliced one (2528) have different sections: do not mix them in one run.
  The spliced gutter is the exception: its copper end takes the outlet and stop of 0028.
* Connection points are in `manifest.json` under `snap.connections`, in metres, with the direction pointing out of the piece.

## What is different
| Family | Courtyard (V4) | Salt side (V5) | Repaired (V6) |
|---|---|---|---|
| 21 Clay gable roof | roof drawn down over a walk 1.9 m wide, turned posts | parapets without an overhang, hidden channel, weight stones; gable above the tiles | ridge hangs through, new post below it; rear half rebuilt at 24 degrees on a knee wall; shored gable |
| 22 Standing seam roof | bent veranda on iron columns | two slopes inwards to a copper channel | lean-to with one half lifted, cheeks at the step |
| 23 Shallow hip roof | corner and straight length of a range round a yard | end like half an octagon | rotten hip foot cut off, low gable below it |
| 24 Sawtooth roof | open shed, louvres instead of glass | copper bow with round-headed lights | two unequal teeth, one new |
| 25 Flat parapet roof | deck with a light well | lead deck with three scuppers and a windbreak | rebuilt corner, patched deck, hatch with a loose lid |
| 26 Curved slate roof | quarter of a ring round a yard, falls inwards | swept from 56 to 16 degrees, no gutter | old bow with spliced ribs in front, straight new rafters behind |
| 27 Ridge | one-sided, with planted pockets | sawn stones with cramps | three kinds of ridge, tied down |
| 28 / 29 Gutter, corner | fired clay on iron cradles; catch box under a valley | cast iron with an overflow lip; corner with a long spitter | hollowed log joined to old copper; drop box between two eaves |
| 30 Downspout | chain of copper cups over a basin | two pipes into one, open channel | three odd pipes into a rain barrel |
| 31 Truss | half truss for a yard lean-to | scissor truss with hold-down straps | queen-post truss, fished, scarfed and propped |
| 32 Roof lantern | green iron vault | low copper dome with stays | five old windows under one roof |
| 33 Chimney | outside hearth with a stack | round tapering stack | leaning stack, upper part rebuilt upright |
| 34 Roof vent | louvred cupola with a vane | H-shaped pipe, no moving parts | odd boards under half a barrel |
| 35 Timber balcony | round an inner yard corner | hung on two rods, sailcloth rail | old half and a deeper new half on a post |
| 36 Stone balcony | parapet of planted troughs | closed box with cut corners and spouts | broken slab made good in timber |
| 37 Gallery | two storeys, with end and yard corner | stone piers, drop boards, copper roof, end wall | splinted post, forked prop, spliced beam |
| 38 Gallery screen | planted trellis | frame with a top-hung storm leaf | three old shutters in one frame |
| 39 Timber stair | straight flight under its own roof | dog-leg tower with grated treads | steep flight on four old stone steps |
| 40 Stone stair | turns in the yard corner, niche below | quarter ring with a runnel | gap bridged in timber |
