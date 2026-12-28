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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1521_ClayGableRoof_YardCatslide4m | primary | 4.05 x 10.92 x 6.63 | 4 x 0 x 0 | 59,966 | 6 | front left corner of the bay: x = 0 on the bay line, y = 0 on the front wall face, z = 0 on the wall head |
| ORRA-1521_ClayGableRoof_YardCatslideEnd | companion | 0.57 x 10.91 x 4.27 | one-off | 9,856 | 6 | same corner as the bay it closes: x = 0 on the bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-1522_SeamMetalRoof_YardVeranda4m | primary | 4 x 3.38 x 4.42 | 4 x 0 x 0 | 14,738 | 7 | line of the columns at the bay line, z = 0 on top of the beam (3.0 m above the floor); the wall stands at y = 3 |
| ORRA-1523_ShallowHipRoof_CloisterCorner | primary | 6.61 x 6.61 x 1.39 | one-off | 16,534 | 8 | outer corner of the building: x = 0 and y = 0 on the outer wall faces, z = 0 wall head |
| ORRA-1523_ShallowHipRoof_CloisterMid3m | companion | 3.03 x 5.15 x 1.23 | 3 x 0 x 0 | 6,254 | 4 | front left corner of the bay: outer wall face y = 0, z = 0 wall head |
| ORRA-1524_SawtoothRoof_YardShed4m | primary | 4.11 x 4.64 x 5.26 | 4 x 0 x 0 | 19,592 | 5 | front left corner of the bay: x = 0 in the valley gutter, y = 0 yard side, z = 0 beam and wall head |
| ORRA-1524_SawtoothRoof_YardShedEnd | companion | 1.11 x 4.16 x 3.39 | one-off | 1,638 | 2 | same corner as the last bay, x = 0 in its valley gutter |
| ORRA-1525_FlatParapetRoof_LightWell4m | primary | 4.06 x 8.04 x 1.89 | 4 x 0 x 0 | 39,538 | 21 | front left corner: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-1526_CurvedSlateRoof_YardExedra | primary | 6.02 x 6.03 x 2.04 | one-off | 17,616 | 6 | centre of the curve on the yard side, z = 0 on the inner wall head |
| ORRA-1526_CurvedSlateRoof_ExedraStraight2m | companion | 2.01 x 3.43 x 2.04 | 2 x 0 x 0 | 3,374 | 1 | inner wall face at the bay line, z = 0 on the inner wall head; the yard lies at -Y |
| ORRA-1527_RidgeCap_YardPent2m | primary | 2.03 x 0.35 x 0.43 | 2 x 0 x 0 | 2,132 | 1 | start of the strip on the upper edge of a 38 degree lean-to roof; the slope falls towards -Y |
| ORRA-1527_RidgeCap_YardPentEnd | companion | 0.38 x 0.34 x 0.57 | one-off | 1,052 | 1 | outer end on the ridge line; the tile runs along +X |
| ORRA-1528_RainGutter_YardClay2m | primary | 2 x 0.18 x 0.13 | 2 x 0 x 0 | 1,984 | 1 | start of the piece on the gutter axis at rim height (point `gutter_front` of the roofs) |
| ORRA-1528_RainGutter_YardClayOutlet | companion | 0.5 x 0.18 x 0.23 | 0.5 x 0 x 0 | 1,106 | 2 | start of the piece on the gutter axis at rim height |
| ORRA-1528_RainGutter_YardClayStop | companion | 0.27 x 0.2 x 0.13 | one-off | 404 | 1 | closed end on the gutter axis at rim height |
| ORRA-1529_RainGutter_YardClayCatchCorner | primary | 0.58 x 0.58 x 0.35 | one-off | 1,564 | 4 | crossing of the two gutter axes at rim height |
| ORRA-1530_Downspout_RainChainBasin | primary | 0.7 x 0.98 x 2.83 | one-off | 11,118 | 2 | wall face on the chain axis at floor level; the street is 0.15 m lower |
| ORRA-1531_TimberTruss_YardHalfTruss4m | primary | 0.35 x 3.97 x 3.69 | one-off | 3,802 | 6 | bay line (middle of the truss) at the front wall face, z = 0 wall head |
| ORRA-1532_RoofLantern_GreenVault | primary | 1.87 x 3.37 x 1.33 | one-off | 7,148 | 4 | centre of the kerb on the roof surface |
| ORRA-1533_ChimneyStack_YardHearth | primary | 1.72 x 1.12 x 6.03 | one-off | 19,480 | 8 | wall face in the middle of the chimney at floor level; the street or yard is 0.15 m lower, the foot goes 0.15 m deeper |
| ORRA-1534_RoofCowl_LouvredCupola | primary | 1.16 x 1.21 x 2.78 | one-off | 8,136 | 2 | centre on the ridge line of a 38 degree roof (point `ridge` of ORRA-0021) |
| ORRA-1534_RoofCowl_CupolaVane | companion | 0.91 x 0.05 x 0.5 | one-off | 252 | 2 | turning axis on the finial of the cupola |
| ORRA-1535_TimberBalcony_YardInnerCorner | primary | 3.26 x 3.26 x 2.55 | one-off | 33,766 | 13 | inner corner of the two yard walls, z = 0 finished floor; the walls stand at y = 0 and x = 0, the yard lies at +X/-Y |
| ORRA-1536_StoneCorbelBalcony_PlantedParapet | primary | 2.66 x 1.19 x 2.23 | one-off | 29,032 | 11 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-1537_TimberGallery_YardTwoStorey4m | primary | 4.01 x 2.36 x 6.85 | 4 x 0 x 0 | 32,242 | 7 | wall face at the bay line, z = 0 finished ground floor (yard 0.15 m lower), upper floor at 3.0 m |
| ORRA-1537_TimberGallery_YardTwoStoreyEnd | companion | 1.02 x 2.36 x 6.85 | one-off | 9,872 | 7 | same corner as the bay it closes |
| ORRA-1537_TimberGallery_YardTwoStoreyCorner | companion | 3.03 x 3.02 x 6.85 | one-off | 23,994 | 9 | inner corner of the two yard walls, z = 0 finished ground floor; the yard lies at +X/-Y |
| ORRA-1538_GalleryScreen_VineTrellis | primary | 1.98 x 0.42 x 2.27 | one-off | 17,942 | 2 | middle between two gallery posts on the post line, z = 0 finished floor (point `screen` of ORRA-0037 and 1537) |
| ORRA-1539_TimberStair_CoveredFlight | primary | 6.7 x 1.49 x 6.14 | one-off | 25,637 | 15 | wall face on the axis of the upper door, z = 0 ground-floor level; yard at -0.15 m, platform at 3.0 m |
| ORRA-1540_StoneStair_YardCornerTurn | primary | 5.9 x 3 x 4.37 | one-off | 20,556 | 14 | wall face on the axis of the upper door, z = 0 ground-floor level; yard at -0.15 m, platform at 3.0 m |
| ORRA-2021_ClayGableRoof_StormParapet4m | primary | 4.05 x 8.59 x 3.33 | 4 x 0 x 0 | 45,844 | 4 | front left corner of the bay: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-2021_ClayGableRoof_StormGableEnd | companion | 0.47 x 8.21 x 3.69 | one-off | 6,526 | 4 | same corner as the bay it closes: x = 0 on the outer face, z = 0 wall head; the wall is 0.32 m thick and stands inside the bay grid |
| ORRA-2022_SeamMetalRoof_ValleyDrain4m | primary | 4 x 8.11 x 1.23 | 4 x 0 x 0 | 14,796 | 5 | front left corner of the bay: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-2023_ShallowHipRoof_PolygonEnd | primary | 5.52 x 9.32 x 2.35 | one-off | 16,228 | 10 | front wall face at the bay line where the end begins, z = 0 wall head; the end lies at -X |
| ORRA-2024_SawtoothRoof_CurvedCopper4m | primary | 4.37 x 8.92 x 2.22 | 4 x 0 x 0 | 25,032 | 8 | front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head |
| ORRA-2025_FlatParapetRoof_ScupperDeck4m | primary | 4 x 8.31 x 2.49 | 4 x 0 x 0 | 13,844 | 8 | front left corner: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-2026_CurvedSlateRoof_SweptEave4m | primary | 4.02 x 9.67 x 3.77 | 4 x 0 x 0 | 22,048 | 12 | front left corner of the bay: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-2026_CurvedSlateRoof_SweptGableEnd | companion | 0.44 x 9.67 x 3.69 | one-off | 6,122 | 24 | same corner as the bay it closes: x = 0 on the bay line, y = 0 front wall face |
| ORRA-2027_RidgeCap_StoneSaddle2m | primary | 2 x 0.44 x 0.27 | 2 x 0 x 0 | 1,052 | 1 | start of the strip on the ridge line (point `ridge` of the 38 degree roofs) |
| ORRA-2027_RidgeCap_StoneSaddleEnd | companion | 0.45 x 0.41 x 0.66 | one-off | 282 | 2 | outer end on the ridge line; the stone runs along +X |
| ORRA-2028_RainGutter_CastOgeeOverflow2m | primary | 2 x 0.23 x 0.29 | 2 x 0 x 0 | 2,302 | 1 | start of the piece on the gutter axis at rim height (point `gutter_front` of the roofs) |
| ORRA-2028_RainGutter_CastOgeeOutlet | companion | 0.5 x 0.19 x 0.31 | 0.5 x 0 x 0 | 1,400 | 2 | start of the piece on the gutter axis at rim height |
| ORRA-2028_RainGutter_CastOgeeStop | companion | 0.27 x 0.23 x 0.29 | one-off | 511 | 1 | closed end on the gutter axis at rim height |
| ORRA-2029_RainGutter_OgeeCornerSpitter | primary | 1.01 x 1.01 x 0.39 | one-off | 1,568 | 3 | crossing of the two gutter axes at rim height |
| ORRA-2030_Downspout_TwinYBranch | primary | 1.06 x 0.99 x 2.83 | one-off | 5,402 | 9 | wall face on the middle axis at floor level; the street is 0.15 m lower |
| ORRA-2031_TimberTruss_ScissorHoldDown8m | primary | 0.43 x 7.97 x 3.86 | one-off | 4,954 | 7 | bay line (middle of the truss) at the front wall face, z = 0 wall head |
| ORRA-2032_RoofLantern_StormDome | primary | 2.82 x 2.82 x 1.6 | one-off | 12,560 | 3 | centre of the drum on the roof surface |
| ORRA-2033_ChimneyStack_StormRound | primary | 3 x 1.32 x 3.21 | one-off | 4,940 | 3 | centre of the stack on the ridge line (point `ridge` of the 38 degree roofs) |
| ORRA-2034_RoofCowl_HPipeStorm | primary | 0.89 x 0.85 x 1.8 | one-off | 3,344 | 5 | centre on the ridge line of a 38 degree roof |
| ORRA-2035_TimberBalcony_RodHung | primary | 3.01 x 1.37 x 2.71 | one-off | 14,842 | 4 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-2036_StoneCorbelBalcony_LookoutBox | primary | 2.71 x 1.54 x 2.09 | one-off | 3,804 | 11 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-2037_TimberGallery_StormBoarded4m | primary | 4 x 2.31 x 3.84 | 4 x 0 x 0 | 13,700 | 10 | wall face at the bay line, z = 0 finished floor (street 0.15 m lower) |
| ORRA-2037_TimberGallery_StormBoardedEnd | companion | 0.52 x 2.35 x 3.84 | one-off | 5,804 | 4 | same corner as the bay it closes |
| ORRA-2038_GalleryScreen_TopHungStorm | primary | 1.89 x 0.17 x 2.39 | one-off | 2,030 | 4 | middle of the gap between two posts on the post line, z = 0 finished floor (point `screen` of ORRA-0037) |
| ORRA-2038_GalleryScreen_StormLeaf | companion | 1.6 x 0.1 x 1.43 | one-off | 1,560 | 1 | hinge line at the top edge, middle of the leaf; hangs down along -Z |
| ORRA-2039_TimberStair_DogLegTower | primary | 4.59 x 2.34 x 4.51 | one-off | 17,193 | 15 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-2040_StoneStair_CurvedRunnel | primary | 5.24 x 4.21 x 4.37 | one-off | 13,504 | 28 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-2521_ClayGableRoof_SaggingRepair4m | primary | 4.05 x 8.92 x 3.72 | 4 x 0 x 0 | 54,879 | 4 | front left corner of the bay: x = 0 on the bay line, y = 0 on the front wall face, z = 0 on the wall head |
| ORRA-2521_ClayGableRoof_SaggingRepairEnd | companion | 2.38 x 8.92 x 6.65 | one-off | 8,802 | 6 | same corner as the bay it closes: x = 0 on the bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-2522_SeamMetalRoof_SteppedPatch4m | primary | 4.02 x 3.36 x 4.16 | 4 x 0 x 0 | 11,904 | 3 | front left corner: x = 0 bay line, y = 0 outer face of the low front wall, z = 0 wall head |
| ORRA-2523_ShallowHipRoof_HalfHipRepair | primary | 4.52 x 9.15 x 2.2 | one-off | 25,348 | 10 | front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head |
| ORRA-2524_SawtoothRoof_OddTeeth4m | primary | 4.12 x 8.23 x 5.33 | 4 x 0 x 0 | 29,190 | 11 | front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head |
| ORRA-2525_FlatParapetRoof_RebuiltCorner4m | primary | 4 x 8.35 x 1.39 | 4 x 0 x 0 | 17,722 | 16 | front left corner: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-2525_FlatParapetRoof_HatchLid | companion | 1.23 x 1.44 x 0.16 | one-off | 1,732 | 1 | hinge line at the edge of the lid, middle of its length |
| ORRA-2526_CurvedSlateRoof_ScarfedBow4m | primary | 4.04 x 8.95 x 4.06 | 4 x 0 x 0 | 19,836 | 6 | front left corner of the bay: y = 0 front wall face, z = 0 wall head |
| ORRA-2526_CurvedSlateRoof_ScarfedBowEnd | companion | 0.5 x 8.95 x 4.07 | one-off | 6,034 | 16 | same corner as the bay it closes |
| ORRA-2527_RidgeCap_MixedRepair2m | primary | 2 x 1.02 x 0.44 | 2 x 0 x 0 | 3,004 | 1 | start of the strip on the ridge line (point `ridge` of the 38 degree roofs) |
| ORRA-2528_RainGutter_SplicedPatch2m | primary | 2 x 0.19 x 0.33 | 2 x 0 x 0 | 1,456 | 1 | start of the piece on the gutter axis at rim height (point `gutter_front` of the roofs) |
| ORRA-2528_RainGutter_SplicedLogSpout | companion | 1.04 x 0.19 x 0.18 | one-off | 590 | 1 | wall corner on the gutter axis at rim height |
| ORRA-2529_RainGutter_DropBoxCorner | primary | 0.72 x 0.83 x 0.69 | one-off | 2,000 | 3 | crossing of the two gutter axes at the rim height of the upper gutter |
| ORRA-2530_Downspout_PatchedBarrel | primary | 1.11 x 0.84 x 2.87 | one-off | 6,748 | 4 | wall face on the pipe axis at floor level; the street is 0.15 m lower |
| ORRA-2531_TimberTruss_ScarfedPropped8m | primary | 0.45 x 7.96 x 5.87 | one-off | 6,596 | 6 | bay line (middle of the truss) at the front wall face, z = 0 wall head |
| ORRA-2532_RoofLantern_ReclaimedSash | primary | 2.21 x 1.68 x 1.16 | one-off | 6,180 | 1 | centre of the lantern on the roof surface |
| ORRA-2533_ChimneyStack_LeaningRebuilt | primary | 2.86 x 0.95 x 3.26 | one-off | 18,638 | 3 | centre of the stack at the ridge line (point `ridge` of the 38 degree roofs) |
| ORRA-2534_RoofCowl_HalfBarrelVent | primary | 1.32 x 1.01 x 1.61 | one-off | 7,216 | 2 | centre on the ridge line of a 38 degree roof |
| ORRA-2535_TimberBalcony_ExtendedProp | primary | 3.36 x 1.73 x 4.37 | one-off | 10,930 | 10 | wall face at the joint between the old and the new part, z = 0 finished floor |
| ORRA-2536_StoneCorbelBalcony_BrokenSlab | primary | 2.57 x 1.33 x 2.23 | one-off | 6,894 | 8 | wall face near the broken edge of the slab, z = 0 finished floor |
| ORRA-2537_TimberGallery_ProppedBay4m | primary | 4.02 x 2.36 x 3.85 | 4 x 0 x 0 | 15,850 | 8 | wall face at the bay line, z = 0 finished floor (street 0.15 m lower) |
| ORRA-2538_GalleryScreen_PatchworkShutters | primary | 1.89 x 0.21 x 2.25 | one-off | 4,304 | 1 | middle of the gap between two posts on the post line, z = 0 finished floor (point `screen` of ORRA-0037) |
| ORRA-2539_TimberStair_SplintedSteep | primary | 1.78 x 5.33 x 4.33 | one-off | 13,358 | 13 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-2540_StoneStair_BridgedGap | primary | 6.34 x 1.25 x 4.38 | one-off | 17,160 | 12 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |

### Notes per asset

* **ORRA-1521_ClayGableRoof_YardCatslide4m**: Bay for a building 8 m deep with a walk 1.9 m wide on the yard side: 38 degrees over the house, 20 degrees over the walk, one roof without a step. Posts every 2 m, floor of the walk 3.0 m below the wall head; stone feet reach 0.30 m lower. Free height 2.15 m under the beam. The eave gutter goes on `gutter_front`, for example ORRA-1528.
* **ORRA-1521_ClayGableRoof_YardCatslideEnd**: Left end with verge boards and a gable wall 0.30 m thick; the walk stays open. The loft opening holds a fixed louvre, dark green. For the right end use a mirrored instance (scale X = -1) at the last bay line, not a turned one: front and back slopes differ.
* **ORRA-1522_SeamMetalRoof_YardVeranda4m**: Veranda 3 m deep along a yard wall: painted boards bent over rolled iron ribs, standing-seam sheets above, slim cast columns every 2 m. Free height 2.84 m under the beam, 2.33 m under the brackets at the columns. Repeats every 4 m along +X. The roof meets the wall 1.07 m above the beam. Floor not included.
* **ORRA-1523_ShallowHipRoof_CloisterCorner**: Corner of a range of buildings 4 m deep round a yard, legs 6 m long: 22 degrees with a 12 degree flare, as ORRA-0023. Outside a lead hip, towards the yard a lead valley that ends in a spout. The yard lies at +X/+Y of the point `yard_corner`. Four corners make a court of 4 x 4 m between the walls; ORRA-1523 CloisterMid3m lengthens a side by 3 m each.
* **ORRA-1523_ShallowHipRoof_CloisterMid3m**: Straight length between two cloister corners, outer face at y = 0, yard face at y = 4. Repeats every 3 m along +X; for the wing along Y turn it by -90 degrees and put it at (0, y + 3, 0).
* **ORRA-1524_SawtoothRoof_YardShed4m**: Tooth 4 m along +X over a shed only 4 m deep that is open to the yard: louvres instead of glass, shingles, a slatted gable. One post per bay carries the beams, the valley pours through a lead spout into the yard. Repeats every 4 m; the low edge laps over the next valley. Rear side boarded, it rests on a wall at y = 4. The last tooth needs a post of its own at x = 4.18 and the end piece of ORRA-1524.
* **ORRA-1524_SawtoothRoof_YardShedEnd**: Last post, wall plate and fascia for the low side of the last tooth.
* **ORRA-1525_FlatParapetRoof_LightWell4m**: Walkable roof 4 x 8 m with an open well of 2.0 x 3.1 m, so that a small yard below gets air and light: stone kerb, green iron railing 0.92 m on a kerb 0.28 m high, lead drip under the lining. Flags fall towards the well, where the water drips into the yard. Clay coping, herb troughs. Close the sides with ORRA-0025 SideParapet. The floor below needs the same opening.
* **ORRA-1526_CurvedSlateRoof_YardExedra**: Quarter of a ring for the round end of a yard: the slates fall inwards, 27 degrees, from a wall with 6 m radius to an inner wall or row of columns with 3 m radius. Two pieces make a half round. Curved copper gutter included, because straight ones do not fit; open its end over an ORRA-0028 stop or outlet. ORRA-1526 ExedraStraight2m goes on straight from either end.
* **ORRA-1526_CurvedSlateRoof_ExedraStraight2m**: Straight 2 m length with the section of the curved piece, 3 m deep. Put its bay start on `start` or its bay end on `end` of the exedra. Repeats every 2 m along +X.
* **ORRA-1527_RidgeCap_YardPent2m**: One-sided ridge: a broad wing on the tiles, a round back and a short apron over the rear board. For lean-to roofs of 38 degrees whose top edge stands free, as over a yard wall. Two tiles carry a clay pocket with houseleek. Repeats every 2 m along +X.
* **ORRA-1527_RidgeCap_YardPentEnd**: Closed left end of the one-sided ridge with a small knob. For the right end use a mirrored instance (scale X = -1).
* **ORRA-1528_RainGutter_YardClay2m**: Fired clay gutter in half-metre lengths with sockets, upright at the back, on green iron cradles; for a fascia 68 mm behind the axis. Repeats every 2 m along +X, the outside is -Y. Does not fit the copper pieces of ORRA-0028: use the clay outlet and corner.
* **ORRA-1528_RainGutter_YardClayOutlet**: Half-metre clay length with a thrown spout and a copper wire strainer. ORRA-1530 RainChain hangs on the outlet point (move it 12 mm outwards).
* **ORRA-1528_RainGutter_YardClayStop**: Closed left end. Push the open side into the socket of the next piece. The right end is ORRA-1528 mirrored in X.
* **ORRA-1529_RainGutter_YardClayCatchCorner**: Inside corner of the clay gutter under a yard valley: a square catch box with a spout, two green iron splash plates stop the water that shoots out of the valley. Comes along +X and turns to -Y, legs 0.5 m from the axis crossing. ORRA-1530 RainChain hangs under the spout.
* **ORRA-1530_Downspout_RainChainBasin**: Copper cups on a chain lead the water from a gutter outlet 0.45 m in front of the wall into a carved stone basin with an overflow lip to the street. For a wall head at 3.0 m; hang it on ORRA-0028 Outlet or on the clay outlet. Heights other than 3.0 m: move the piece and let the basin sink or stand on a slab.
* **ORRA-1531_TimberTruss_YardHalfTruss4m**: Half truss for lean-to roofs of 38 degrees and 4 m depth along a yard wall, one per bay line. Three struts fan out from the foot of the wall post, which stands on two stone corbels. Same pitch, eave and purlin line as the front half of the queen-post truss ORRA-0031.
* **ORRA-1532_RoofLantern_GreenVault**: Barrel vault of green iron and glass on a stone kerb with lead aprons, 1.5 x 3.0 m outside, open below. For flat roofs over a yard passage or gallery; the opening in the roof must not be larger than 1.28 x 2.78 m. Glass: opaque dark material with Nanite on, or the see-through one (Nanite off, 2 automatic LODs) where the room below is open to the player.
* **ORRA-1533_ChimneyStack_YardHearth**: Outside chimney for a yard wall: an open hearth under a brick arch with a stone hob, shoulders covered with slate, a brick stack with two pots to 5.5 m. It stands on the ground against the wall. No fire, light or smoke inside: place your own at `hearth`. The iron pot is part of the mesh.
* **ORRA-1534_RoofCowl_LouvredCupola**: Ventilating cupola 0.92 m square for stables, workshops and yard buildings: arched green louvres on four sides, swept lead roof. The vane is a separate mesh on `vane_axis`. The lower 0.5 m disappears in the roof.
* **ORRA-1534_RoofCowl_CupolaVane**: Vane in the shape of a small sailing boat, turns freely about Z. The point is on -X and looks into the wind.
* **ORRA-1535_TimberBalcony_YardInnerCorner**: Balcony round an inner yard corner, both arms 3.0 m long and 1.10 m deep, joists 0.26 m into the walls. A diagonal beam with its own strut carries the corner. Green lattice railing 1.02 m, two flower boxes on iron hangers. Doors on either wall, same floor level.
* **ORRA-1536_StoneCorbelBalcony_PlantedParapet**: 2.6 x 1.1 m on two swept corbels with a flat arch between them. The parapet is made of four stone troughs 0.56 m high with herbs, an iron rail with rings on top reaches 1.02 m. Standing room behind the troughs 0.74 m deep and 1.88 m wide.
* **ORRA-1537_TimberGallery_YardTwoStorey4m**: Two-storey gallery 2 m deep on the grid of ORRA-0037: posts every 2 m, stone floor below, boarded walk with a green lattice railing at 3.0 m, shingle roof. Repeats every 4 m along +X. Free height 2.6 m below, 2.4 m above. The upper roof meets the wall at 6.37 m. The upper walk is reached through doors, or from ORRA-0039 or 1539 at an open end.
* **ORRA-1537_TimberGallery_YardTwoStoreyEnd**: Left end with post, side railing upstairs and a boarded gable; the ground floor stays open. For the right end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-1537_TimberGallery_YardTwoStoreyCorner**: Turns the two-storey gallery round an inner yard corner, both arms 3.0 m from the corner; lead valley over the corner post. Bays follow along +X at (3, 0, 0). Along the other wall use a bay turned by +90 degrees at (0, -7, 0), so that its end meets this piece.
* **ORRA-1538_GalleryScreen_VineTrellis**: Living screen for the space between posts 2 m apart: planted box, green lattice 2.18 m high, climbers on both sides. Stands on its own feet, nothing is fixed to the posts. Leaves are real geometry, two-sided, no transparency.
* **ORRA-1539_TimberStair_CoveredFlight**: Straight flight of 18 risers (0.175 / 0.265 m) along the wall under its own raking shingle roof, copper sheet over the platform. Clear width 0.97 m, headroom 2.2 m over the treads. The space below is boarded off, open at the back only through the wall. Needs 5.2 m of wall to the left and 1.2 m to the right of the door axis, 1.5 m of yard depth. No windows between 2.4 and 5.6 m along the flight.
* **ORRA-1540_StoneStair_YardCornerTurn**: Solid stair in the inner corner of a yard: seven risers along the left wall, square landing, eleven risers along the door wall, platform with an arched niche and a bench below, planted trough beside the flight. Riser 0.175, going 0.285, width 1.25 m. The corner of the yard walls is 5.10 m to the left of the door axis.
* **ORRA-2021_ClayGableRoof_StormParapet4m**: 8 m deep bay, 38 degrees, same ridge height and truss line as ORRA-0021, but without an overhang: the wind finds no edge. Low parapets hide a lead channel that empties through one stone spout per bay and side. Two rows of weight stones lie behind hooked poles, the first course is bedded in mortar. Repeats every 4 m along +X.
* **ORRA-2021_ClayGableRoof_StormGableEnd**: Gable wall that stands 0.30 m above the tiles, with stone coping, kneelers and lead steps on the inner side: closes the roof without a verge. Set the first bay 0.32 m further along +X, or let the wall overlap the bay. For the right end turn it by 180 degrees about Z at (x end, 8, 0).
* **ORRA-2022_SeamMetalRoof_ValleyDrain4m**: Both slopes fall 8 degrees inwards to a wide copper channel with a walking board, so no water and no spray runs down the outer walls. Edges closed with tarred boards and copper, iron bars hold the sheets. The two channel beams need a post or cross wall under every bay line at y = 4. Outlet at x = 2 for an inside pipe; the small standpipe beside it is the overflow. Free height below the beams is 0.88 m less than at the walls.
* **ORRA-2023_ShallowHipRoof_PolygonEnd**: Left end for the 8 m hipped roof, cut like half an octagon so that the wind slides past: same 22 / 12 degree profile, eaves 0.50 m, ridge height and bay line as ORRA-0023, whose 4 m bays follow at +X. The walls below stand on the points (0,0), (-1.657,0), (-4,2.343), (-4,5.657), (-1.657,8), (0,8). Copper box gutter with storm straps, two long spouts. For the right end turn it by 180 degrees about Z at (x end, 8, 0).
* **ORRA-2024_SawtoothRoof_CurvedCopper4m**: Tooth 4 m along +X and 8 m deep like ORRA-0024, but the back is one copper bow without an edge for the wind, and the steep face has eight small round-headed lights in tarred boards. Valley 0.55 m wide with a walking board and a lead spout at both ends. The bow of the last tooth laps 0.3 m over the next valley: finish the row with ORRA-0024 End. Glass: opaque dark material.
* **ORRA-2025_FlatParapetRoof_ScupperDeck4m**: Walkable lead deck 4 x 8 m: sheets with rolls fall 9 cm to the front parapet, where three copper scuppers empty into hopper heads. The back wall is raised to 1.62 m as a windbreak with slits; stone benches stand in its shelter. Loose walking boards protect the lead. The hopper heads take pipes of ORRA-0030 (axis 0.125 m in front of the wall). Close the sides with ORRA-0025 SideParapet.
* **ORRA-2026_CurvedSlateRoof_SweptEave4m**: Slates on ribs that sweep from 56 degrees at the ridge to 16 degrees at the eave: the wind presses the roof down and the water leaves the wall by 0.80 m. No gutter, the copper edge throws the water off; put gravel or paving with a fall below. Copper bands hold the courses. 8 m deep, ridge 4.0 m above the wall head, repeats every 4 m along +X.
* **ORRA-2026_CurvedSlateRoof_SweptGableEnd**: Left end: rubble gable 0.30 m thick with a round light, the verge laps only 0.10 m and is wrapped in copper. For the right end turn it by 180 degrees about Z at (x end, 8, 0).
* **ORRA-2027_RidgeCap_StoneSaddle2m**: Three heavy sawn stones on a mortar bed, lead in the joints, iron cramps across them: a ridge that no storm lifts. For 38 degree clay roofs, laid instead of clay ridge tiles. Repeats every 2 m along +X.
* **ORRA-2027_RidgeCap_StoneSaddleEnd**: End stone with a square block and a hold-down iron on the gable face. For the other end turn it by 180 degrees about Z.
* **ORRA-2028_RainGutter_CastOgeeOverflow2m**: Cast-iron ogee gutter in two bolted lengths for a fascia 68 mm behind the axis, twice the section of ORRA-0028. The low lip in the second length spills over to the street before the water reaches the wall. Bars over the top hold it in a storm. Repeats every 2 m along +X.
* **ORRA-2028_RainGutter_CastOgeeOutlet**: Half-metre casting with a square funnel and a leaf grate. ORRA-2030 hangs under two of these, 0.90 m apart.
* **ORRA-2028_RainGutter_CastOgeeStop**: Closed left end; the right end is a mirrored instance (scale X = -1).
* **ORRA-2029_RainGutter_OgeeCornerSpitter**: Outside corner of the cast gutter: comes along +X with the street at -Y and turns to +Y, legs 0.5 m. When the pipes are full the long spitter throws the water 0.66 m clear of the corner. Its stay runs back under the eave: fix it to the corner of the wall plate.
* **ORRA-2030_Downspout_TwinYBranch**: Two copper pipes from gutter outlets 0.90 m apart run together into one iron pipe with a cleaning eye and a guard against carts, then into an open stone channel. For a wall head at 3.0 m and ORRA-2028 Outlet. If the lower part is blocked, the water shows at the eye instead of soaking the wall.
* **ORRA-2031_TimberTruss_ScissorHoldDown8m**: Scissor truss for the 8 m roofs of 38 degrees: two crossing braces instead of a tie beam, so the room below stays open to 1.9 m above the wall head in the middle. Iron straps run 1.1 m down the inner wall faces and hold the roof down. Same purlin and ridge lines as ORRA-0031; walls need to be thick or buttressed.
* **ORRA-2032_RoofLantern_StormDome**: Low copper dome on an eight-sided drum with eight round lights and a small vent on top: nothing for the wind to grip, four stays hold it. For flat or lead roofs; the opening below may be up to 1.55 m wide. Open underneath. Glass: opaque dark material with Nanite on, or the see-through one (Nanite off, 2 automatic LODs) if the room is open to the player.
* **ORRA-2033_ChimneyStack_StormRound**: Round, tapering, thickly limewashed stack on a square foot: no corner for the wind. A slate on five stubs with a weight stone keeps the rain out, two stays run along the ridge. The part below the ridge line disappears in the roof; lead shaped for 38 degrees. No smoke and no flue inside.
* **ORRA-2034_RoofCowl_HPipeStorm**: Vent without moving parts for places where the wind never rests: the crossbar feeds two upright pipes that are open at both ends, so a gust from above or below pulls instead of pushing back. Copper on a tarred timber box with lead shaped for 38 degrees. The crossbar lies along the ridge.
* **ORRA-2035_TimberBalcony_RodHung**: 2.9 x 1.1 m, hung on two iron rods with turnbuckles from wall plates 2.35 m above the floor, so that nothing stands under it. Tarred frame, open slatted deck, sailcloth laced between the posts against the spray. The rods pass outside the railing. Keep window openings clear of the anchor points.
* **ORRA-2036_StoneCorbelBalcony_LookoutBox**: Closed stone box with cut corners, 2.6 x 1.25 m, on three rolled corbels. The parapet is 1.08 m high and stands on small feet, so that spray runs out under it; two lead spouts lead off the rest. Two seats beside a door up to 1.2 m wide.
* **ORRA-2037_TimberGallery_StormBoarded4m**: Gallery on the grid of ORRA-0037 for the windward side: stone piers and a low wall in every second field, tarred posts, copper roof. Loose boards drop into grooves above the wall, four are in place, two lean against the house. The slatted floor drains to the street. Openings 1.6 m wide between the walled fields. Repeats every 4 m along +X.
* **ORRA-2037_TimberGallery_StormBoardedEnd**: Windward end: low stone wall, tarred boards up to the roof, corner pier. For the right end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-2038_GalleryScreen_TopHungStorm**: Frame for the space between two posts 2 m apart, boarded below, with a leaf hinged at the top (StormLeaf, separate mesh on `leaf_hinge`). Opened, the leaf shades the gallery; closed, it takes the storm. Stone sill stands on the ground.
* **ORRA-2038_GalleryScreen_StormLeaf**: Turns about its own X axis on `leaf_hinge`: roll 0 = closed, about -65 degrees = propped open as a sunshade (in Unreal: test the sign after import). Two stay bars are folded on the outside. Free height under the open leaf 1.55 m at the outer edge: it stands over the street side, not over the walk.
* **ORRA-2039_TimberStair_DogLegTower**: Compact dog-leg: nine risers to the left on the street side, turn on a landing at 1.43 m, nine risers back along the wall. Riser 0.175, going 0.265, clear width 0.90 m. Treads of iron bars, slatted platforms and wire rails let wind and spray through; posts are tarred and strapped to their stones, tie rods stiffen the frame. Needs 3.9 m of wall to the left and 0.7 m to the right of the door axis, 2.2 m of street depth.
* **ORRA-2040_StoneStair_CurvedRunnel**: Quarter-round stair that leaves the wall: 18 risers of 0.175 m, going 0.28 m in the middle, 0.95 m clear between the outer parapet and the inner rail. A copper-lined runnel along the inner edge carries spray and rain down to the street, the thick parapet on the outside breaks the wind. Needs 4.4 m of wall to the left and 0.8 m to the right of the door axis, 3.8 m of street depth.
* **ORRA-2521_ClayGableRoof_SaggingRepair4m**: Bay on the grid of ORRA-0021 with the same eave and ridge height at both bay lines; between them the ridge hangs 0.11 m through and a new post with wedges holds it. Front: old rafters with new ends scarfed on, one doubled, three patches of new tiles and a copper sheet. Rear: rebuilt at 24 degrees on a boarded knee wall 1.1 m high, so the loft gains headroom. The rear eave is 1.5 m higher than the front eave. The post needs a floor or beam below.
* **ORRA-2521_ClayGableRoof_SaggingRepairEnd**: Left end for the unequal roof: gable wall with a rebuilt brick corner, a loft hatch boarded up and two raking shores that stand on the ground 3.15 m below the wall head. For the right end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-2522_SeamMetalRoof_SteppedPatch4m**: Lean-to 3 m deep on the lines of ORRA-0022. The left 2.4 m are the old 14 degree roof with three patches; the right 1.6 m were lifted to 20 degrees for headroom and laid in copper. Boarded cheeks close both sides of the step, so ORRA-0022 fits on either side. A purlin of two lengths rests on a new post 2.6 m below the wall head.
* **ORRA-2523_ShallowHipRoof_HalfHipRepair**: Repaired end for the hipped roof of ORRA-0023, same joint at x = 4: the rotten foot of the hip was cut off and closed with a low weatherboarded gable, so only the upper half is still hipped. Front in old slate with new patches, rear relaid in shingles with an open eave. Knee braces need 0.6 m of plain wall below the wall head. For the other end turn it by 180 degrees and put it at (4 n, 8, 0); slate and shingle sides then swap.
* **ORRA-2524_SawtoothRoof_OddTeeth4m**: Two teeth in the space of one ORRA-0024: an old low one 1.6 m wide with boarded and cracked lights, and a new one 2.4 m wide and 1.95 m high. Repeats every 4 m along +X with ORRA-0024; the last bay needs ORRA-0024 EndEave. The spliced valley beam rests on a new post on a floor 3.0 m below the wall head.
* **ORRA-2525_FlatParapetRoof_RebuiltCorner4m**: Terrace on the grid of ORRA-0025: the front parapet is broken off in steps and made good with a timber rail, the back wall was raised again in new brick. Front half in the old clay paving, rear half in tarred cloth under battens with a duckboard to a roof hatch of 1.00 x 1.25 m (HatchLid, separate mesh on `hatch_hinge`). Next bay every 4 m along +X; the ends differ: old parapet on the left, on the right the rail meets a brick stop end that closes the parapet of the next bay.
* **ORRA-2525_FlatParapetRoof_HatchLid**: Copper-covered lid for the roof hatch, turns about its own Y axis: pitch 0 = closed (in Unreal: test the sign after import), about 100 degrees = laid back.
* **ORRA-2526_CurvedSlateRoof_ScarfedBow4m**: The front keeps the bow of ORRA-0026, 62 to 20 degrees, with new slates and two plank ribs spliced with iron plates. The rear bow was given up: straight new rafters at 41 degrees on a purlin with two raking struts. Same ridge height and wall lines as ORRA-0026, but a bay of one next to a bay of the other shows the step at the rear.
* **ORRA-2526_CurvedSlateRoof_ScarfedBowEnd**: Left end: brick gable with a curved and a straight side, a corner rebuilt in new brick, anchor plates and a loading door that is barred shut. For the right end use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-2527_RidgeCap_MixedRepair2m**: Two metres of ridge for 38 degree roofs: tiles of three makes, lead over a gap, old and new mortar, slate wedges and wires weighted with stones. Repeats every 2 m along +X; use it in short runs between ORRA-0027, the pattern shows after three.
* **ORRA-2528_RainGutter_SplicedPatch2m**: A hollowed log for 1.1 m, then a length of old copper, joined with a lead sleeve and wire; three kinds of support. Same axis and fascia line as ORRA-0028, whose outlet and stop also fit the copper end. Repeats every 2 m along +X.
* **ORRA-2528_RainGutter_SplicedLogSpout**: Left end of the log: runs 0.34 m past the corner and tapers to a spout. For the right end use a mirrored instance (scale X = -1).
* **ORRA-2529_RainGutter_DropBoxCorner**: Outside corner for two eaves at different heights: old copper from -X runs into a lead-lined box of odd boards, a hollowed log leaves it towards +Y 0.15 m lower. An overflow lip points to the street. The wooden stay leans on the corner of the house 0.6 m below the gutter.
* **ORRA-2530_Downspout_PatchedBarrel**: Three odd lengths of pipe, copper, boards and iron, end in a rain barrel with new staves, a wooden tap and a copper overflow. For a wall head at 3.0 m, under the outlet of ORRA-0028. Takes 0.8 m of street depth.
* **ORRA-2531_TimberTruss_ScarfedPropped8m**: The queen-post truss of ORRA-0031 after many repairs, for the same 8 m span, purlins and ridge: one principal with a new foot, one with doubled flanks, the cracked tie beam fished with bolted planks and wedged up on a post. The post stands on a floor 3.0 m below the wall head.
* **ORRA-2532_RoofLantern_ReclaimedSash**: Skylight put together from five old windows of different houses under a sloping roof, half copper, half shingles, weighted with stones. For flat roofs over an opening of up to 1.80 x 1.20 m, open underneath. Glass: opaque dark material with Nanite on, or the see-through one (Nanite off, 2 automatic LODs) if the room is open to the player.
* **ORRA-2533_ChimneyStack_LeaningRebuilt**: The old stack leans 4 degrees along the ridge; the upper 0.9 m were taken down and rebuilt upright in new brick. Two bands, a tie rod to the ridge on one side, a timber prop on the other; one clay pot, one iron pipe. The part below the ridge line disappears in the roof; lead shaped for 38 degrees. No smoke and no flue inside.
* **ORRA-2534_RoofCowl_HalfBarrelVent**: Loft vent of odd boards on the ridge, its hood is half of a split barrel with the hoops still on, tied down with rope. Louvres on the two long sides, slatted ends. Lead shaped for 38 degrees.
* **ORRA-2535_TimberBalcony_ExtendedProp**: Old balcony 1.75 x 0.82 m on curved brackets, lengthened by 1.55 m and made 1.42 m deep; both parts are open to each other. The new part stands on one post with a splinted crack, 3.15 m to the ground. Floor boards change direction at the joint, the step there is 6 mm.
* **ORRA-2536_StoneCorbelBalcony_BrokenSlab**: Half of the stone slab is gone: 1.2 m still lie on two corbels, one of them strapped back to the wall; the other 1.3 m are timber on struts, scribed to the ragged edge and tied with flat irons. Iron rail on the stone, plank rail on the timber, lashed together.
* **ORRA-2537_TimberGallery_ProppedBay4m**: Bay on the grid of ORRA-0037, ends of ORRA-0037 fit. The left post is cracked and splinted, the right one gave way to a forked prop on a new sole, the beam is spliced between them. Roof half shingles, half copper; new boards in the floor; the middle field is railed off, the way in is at the bay lines. Repeats every 4 m, best mixed with ORRA-0037.
* **ORRA-2538_GalleryScreen_PatchworkShutters**: Three leaves from three houses between two new and old bars: a louvred shutter with lost slats, a short boarded door with bars above it, a panelled leaf. For posts 2 m apart, fixed with iron hooks. One mesh, nothing opens.
* **ORRA-2539_TimberStair_SplintedSteep**: Runs straight out from the wall: four worn stone steps of an older stair, then a steep timber flight, riser 0.175, going 0.225 (38 degrees), clear width 0.90 m. One stringer is new, the cracked one is splinted and lashed; new treads next to old ones. Platform 1.24 x 1.15 m on two unlike posts. Needs 5.4 m of depth in front of the wall and only 1.3 m of wall.
* **ORRA-2540_StoneStair_BridgedGap**: Stone stair along the wall whose middle has fallen out: seven stone steps, six timber treads on two beams over the gap of 1.7 m, four stone steps and a masonry platform. Riser 0.175, going 0.285, clear width 1.0 m. Old iron rail on the stone, planks over the bridge. Four posts in the gap carry the beam ends. Needs 5.6 m of wall to the left and 0.75 m to the right of the door axis.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_BrickFace_Replaced | 1.0 | 1024 px | 1.32 x 0.98 x 0.82, everywhere |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile_Replaced | 1.0 | 1024 px | 1.28 x 0.98 x 0.82, everywhere |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_GardenLeaf | 0.25 | 512 px |  |
| M_BM_GardenLeaf_Bloom | 0.25 | 512 px | 1.75 x 0.82 x 4.2, everywhere |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Fresh | 4.0 | 2048 px | 1.06 x 1.05 x 1.02, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.07 x 0.135 x 0.092, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RoofSlate_Replaced | 1.0 | 1024 px | 1.45 x 1.42 x 1.38, everywhere |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_Tarred | 1.0 | 1024 px | 0.17 x 0.16 x 0.155, everywhere |
| M_BM_TernePlate | 2.0 | 2048 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Tarred | 2.0 | 2048 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 67 passed clean, 14 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1524_SawtoothRoof_YardShedEnd: pivot: origin is 3.182 m outside the bounds
* ORRA-1530_Downspout_RainChainBasin: pivot: origin is 0.099 m outside the bounds
* ORRA-1531_TimberTruss_YardHalfTruss4m: pivot: origin is 0.050 m outside the bounds
* ORRA-2025_FlatParapetRoof_ScupperDeck4m: seam_x: all 114 open seam vertices lie within 1 mm of the opposite edge; 3 of 333 capped seam vertices are more than 1 mm from the opposite edge (worst 94.3 mm): ends are closed, so a visible step, not a hole
* ORRA-2031_TimberTruss_ScissorHoldDown8m: pivot: origin is 0.017 m outside the bounds
* ORRA-2035_TimberBalcony_RodHung: texel_density: M_BM_RopeFibre: 2.73x the density its 0.125 m tile implies
* ORRA-2526_CurvedSlateRoof_ScarfedBow4m: seam_x: all 136 open seam vertices lie within 1 mm of the opposite edge; 4 of 1248 capped seam vertices are more than 1 mm from the opposite edge (worst 60.7 mm): ends are closed, so a visible step, not a hole
* ORRA-2530_Downspout_PatchedBarrel: texel_density: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies
* ORRA-2531_TimberTruss_ScarfedPropped8m: pivot: origin is 0.020 m outside the bounds
* ORRA-2534_RoofCowl_HalfBarrelVent: texel_density: M_BM_RopeFibre: 2.26x the density its 0.125 m tile implies
* ORRA-2535_TimberBalcony_ExtendedProp: texel_density: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies
* ORRA-2536_StoneCorbelBalcony_BrokenSlab: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-2537_TimberGallery_ProppedBay4m: texel_density: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies
* ORRA-2539_TimberStair_SplintedSteep: texel_density: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The white figure is 1.75 m tall, the cube 1 m. Fixed parts are shown with their
moving parts in place. The `_assembly_*.png` pictures join the finished meshes by their connection points; plain walls, floors and thin posts in them are stand-ins and not part of
the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
All tests ran in Blender or on the FBX files, none in Unreal.
* **File check:** every FBX was read back and compared with the manifest (names, size, materials, UV areas, collision hulls, normals). 67 pieces pass without a
  remark, 14 with one, none fails. Remarks: the pivot lies outside the mesh in 1524 end (3.18 m, on purpose: same corner as its bay), 1530, 1531, 2031 and 2531 (2 to 10 cm); the rope
  texture is 2 to 2.7 times finer than its nominal size in seven pieces; 3 of 43 end vertices of 2025 and 7 of 1,313 of 2526 do not
  meet their neighbour exactly.
* **Face directions:** 81 of 81 meshes show no part from the wrong side.
* **Views from the street and from the walkable floor:** no holes in pieces seen from the front. Stairs, chimneys and balconies are open where they touch the wall, roof bays where
  the next bay or the end piece follows; from there you look into them.
* **Bay joints:** 18 bays were set against themselves and measured (`joints.json`): 16 meet within 1 mm. 2526 meets within 1 mm except for a few points inside the roof
  build-up (up to 61 mm, not visible from outside). 2537 has shingles at one end and copper at the other, a step of up to 31 mm that shows from close by. 1528, 2024, 2525 and 2528 have different ends on purpose (sockets, valley and crest, old and new parapet, log and copper) and were judged from pictures.
* **Next to Batch_008:** the upper surface of 2021, 2521 (front), 2025, 1525, 2525, 2037 and 2537 lies within 25 mm (median) of the older bay beside it. The rear slopes of 2521 and
  2526 do not follow the old bays, see the weak points.
* **Walking:** a body 0.72 m wide and 1.92 m tall reaches every floor of the 19 pieces that can be entered, once with the collision hulls and once with the visible mesh.
* **Thresholds:** 15 door and gallery openings were tested for open slits under the threshold and missing floor behind it. Six are still listed by the tool and were looked at: 1535,
  1539, 2535 and 2536 dock onto your house wall, which closes the view behind them; the openings of 2037 and 2537 lie on the bay line, where the next bay is missing in the file. With two
  bays side by side nothing is open there.
* **Loose parts:** each piece was searched for parts that touch nothing. What is left over 5 mm: wall plates and ledgers that lie on your house wall, single leaves and flowers (up to
  6 cm from the stem), and hidden joints under roof coverings and floor boards (up to 14 mm).
* **Wood grain:** 16 of 507 flat boards have the grain across their longest side. They are short boards in the tips of gables and three-cornered wedges; all were looked at and are right.
* **Pictures:** every preview and close-up was looked at, faults that showed were corrected and the piece was rendered again.

## Known weak points
* Nothing here has been seen in Unreal.
* **Loads are designed by eye and rule of thumb.** Riser, going, rail height and headroom were checked, strength was not calculated. The mended pieces are meant to look mended;
  they are not a guide for real repairs.
* **2038:** the open leaf ends 1.55 m above the walk. It must stand over the street side or over planting, not over a path.
* **2521:** the rear eave lies 1.5 m higher than the front eave. A house with this roof needs its own rear gutter height.
* **2521 end:** the raking shores need 2.1 m of free ground beside the gable and a wall head 3.0 m above the floor.
* **2526:** the rear slope is straight and lies up to 0.6 m below the bow of 0026. A bay of one beside a bay of the other shows that step at the rear.
* **2523:** slate in front, shingles behind. Turned by 180 degrees for the other end, the coverings swap sides along the ridge. Use one such end per roof if that disturbs.
* **1523, 1526:** the inner supports (arcade, posts) are not included; the assembly pictures use stand-ins.
* **Plants** (1525, 1527, 1535, 1536, 1538, 1540) are fixed geometry without wind movement.
* Long rows of the same roof bay repeat the same tiles and patches. Break them up with chimneys, vents, lanterns and bays of the older batches.
* The moving leaves and lids have simple box collision. A leaf that moves in the game needs its own movable actor.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2024_SawtoothRoof_CurvedCopper4m`: the storm panels of the window band now have an inner side. `2026_CurvedSlateRoof_SweptGableEnd` and `2526_CurvedSlateRoof_ScarfedBowEnd`: the end of the ridge roll is closed; in `2526` the gable wall now reaches the roof boards on the straight side, and a lining closes the joints of the loading door. `2032_RoofLantern_StormDome`: the drum has an inner wall. `2533_ChimneyStack_LeaningRebuilt`: the cowl has an underside. Origin, size, connection points, collision and material names are unchanged.
* `2024_SawtoothRoof_CurvedCopper4m`: a timber core under the lead of the ridge closes a line of light. `2533_ChimneyStack_LeaningRebuilt`: the mortar now reaches the cap of the chimney. Origin, size, connection points, collision and material names are unchanged.
* `2526_CurvedSlateRoof_ScarfedBow4m`: both ends of the ridge now have the same shape and height, so the roll runs on without a step when bays follow one another. Origin, size, connection points, collision and material names are unchanged.
