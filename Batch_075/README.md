# Batch_075 - Construction kit completions

21 meshes that the settlement construction kit (`ORRA-0221` to `0240` and their versions, Batch_018, 034 and 055) lacked for two kinds of real houses: **L-shaped houses**, which need a valley in the roof, and **hipped houses**, which have no gables. With them come roofs for the cut-off corners, inner walls with a door, a floor with an opening for a stair one can walk up, and two end rails with a way through.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the kit piece it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

All pieces stand on the grid of the kit: 2.00 m in plan, 3.00 m from floor to floor, roof 3 up on 4 along, turns in steps of 90 degrees. Yaw is given for Blender; **in Unreal it has the opposite sign**. "Mirror" means Scale X = -1.

## 1. Hip and valley (`0231`, `0232`)
Put all pieces of one hip or valley at the grid point of the wall corner, at the height of the wall head.

| Piece | For | Place (corner of the house at 0, 0; walls along +x and +y) |
|---|---|---|
| `RoofPanel_HipLeft` | half panel, hip on its left side | (0, 0), yaw 0 |
| `RoofPanel_HipRight` | half panel, hip on its right side | (0, 2), yaw -90 |
| `RidgeJoint_Hip` | hip rafter below, cap boards, log and yokes above | (0, 0), yaw 0 |
| `EaveExtension_HipCorner` | corner of the eave with a strut | (0, 0), yaw 0 |

| Piece | For | Place (inner corner at 0, 0; one wall comes from -x, the other goes to -y) |
|---|---|---|
| `RoofPanel_ValleyRight` | half panel, valley on its right side | (0, 0), yaw 0 |
| `RoofPanel_ValleyLeft` | half panel, valley on its left side | (0, 2), yaw -90 |
| `RoofPanel_ValleyGutter` | valley rafter and lead gutter | (0, 0), yaw 0 |
| `EaveExtension_ValleyCorner_2m` | eave of both walls, 2.00 m on each side | (0, 0), yaw 0 |

* **Left and right are seen from outside, from the eave.** Do not mirror roof panels: every second course of shakes sticks out 5 cm and fits only into the true neighbour.
* Where a hip or valley ends, `RidgeJoint_2m` begins at the same point. No extra piece is needed where two hips and a ridge, or a hip, a valley and two ridges meet.
* For a house 8 m deep set a second row of the same pieces 2.00 m further in and 1.50 m higher.
* At the inner corner of the walls stands the ordinary `CornerPost_3m`, at the grid point, yaw 0.

## 2. Roofs over cut corners (`0730`, `0230`, `1230`)
`RoofCorner_Cut1m`, `RoofCorner_Cut2m`, `RoofCorner_Cut4m`: place them at the origin and with the yaw of the angled corner below, one storey higher. Each brings its eave, its hips and its caps with it. The slope over the slanting wall is steeper (46.7 degrees) so that eave and ridge stay level.

| Piece | Fills | Next to it |
|---|---|---|
| `RoofCorner_Cut1m` | 2 x 2 m | ordinary panels from the next grid line; `RidgeJoint_Hip` and hip panels one row up |
| `RoofCorner_Cut2m` | 2 x 2 m | the same |
| `RoofCorner_Cut4m` | 4 x 4 m, 3.00 m high | two rows of panels; a house 8 m deep. The eave leaves room for the bay window of `1230` |

These corners belong to **hipped roofs**. Under a gable they do not fit.

## 3. Inner walls (`0225`, `0228`)
| Piece | Length | From |
|---|---|---|
| `InnerWall_184`, `InnerDoorWall_184` | 0.16 to 2.00 m | a timber outer wall |
| `InnerWall_170`, `InnerDoorWall_170` | 0.30 to 2.00 m | a stone outer wall |
| `InnerWall_200` | 0 to 2.00 m | another inner wall |
| `InnerDoorLeaf` | 0.90 x 2.07 m | hangs on the point `hinge` of a door wall |

* **The middle of the wall lies on the grid line**, not its face as with outer walls. The wall is 0.16 m thick and finished on both sides.
* A house 4 m deep takes two pieces, the second one mirrored. 6 m and more: `InnerWall_200` in between.
* The wall is 2.95 m high, the plate on top goes just under the floor boards of the next storey.
* The door opens towards -Y of the wall (Blender axes), 0 to 165 degrees. It is 0.86 m wide in the clear when open. Turn the wall by 180 degrees, not the leaf, if it has to open the other way. In a mirrored wall mirror the leaf as well.
* Keep the door away from a stair foot and from the swing of an outer door.

## 4. Stair well (`0221`)
`FloorPanel_StairWell_Long`: floor of 2 x 4 m with an opening of 1.19 x 3.50 m, and `FloorPanel_StairWell_LongGuard`, a rail round three sides, at the same origin. The stair is made of pieces the kit already has, measured from the origin of the floor:

| Piece | Place | Yaw |
|---|---|---|
| `StairModule_2m`, first flight | (0.50, 0, -3.00) | 0 |
| `StairModule_2m`, second flight | (0.50, 2.00, -1.50) | 0 |
| `StairModule_Rail`, left | as each flight | 0 |
| `StairModule_Rail`, right, mirrored | x = 1.50, else as each flight | 0 |

The stair arrives at the edge y = 4.00: an ordinary floor panel has to follow there. The older `FloorPanel_StairWell_4m` (`1221`) stays the piece for the steep ship's stair.

## 5. End rails with a way through (`0234`, `1234`)
`BalconyModule_EndRailOpen` for the timber balcony 1.50 m deep, `BalconyModule_GalleryEndOpen` for the iron gallery 2.00 m deep. The way through is 1.00 m wide and lies next to the wall, as wide as `StairModule_2m`. Left end as built, right end mirrored.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0231_RoofPanel_HipLeft | companion | 2.05 x 2.03 x 1.62 | 2 x 2 x 1.5 | 2,738 | 1 | outer edge of the wall head, left end of the grid square |
| ORRA-0231_RoofPanel_HipRight | companion | 2.05 x 2.03 x 1.62 | 2 x 2 x 1.5 | 2,812 | 1 | outer edge of the wall head, left end of the grid square |
| ORRA-0231_RoofPanel_ValleyLeft | companion | 1.89 x 1.92 x 1.42 | 2 x 2 x 1.5 | 2,544 | 1 | outer edge of the wall head, left end of the grid square |
| ORRA-0231_RoofPanel_ValleyRight | companion | 1.9 x 1.96 x 1.42 | 2 x 2 x 1.5 | 2,576 | 1 | outer edge of the wall head, left end of the grid square |
| ORRA-0231_RoofPanel_ValleyGutter | companion | 2.26 x 2.26 x 1.88 | 2 x 2 x 1.5 | 1,218 | 1 | foot of the valley, on the inner corner of the two wall heads |
| ORRA-0231_EaveExtension_HipCorner | companion | 0.98 x 0.98 x 1.19 | 0.5 x 0.5 x 0 | 2,174 | 1 | outer corner of the two wall heads |
| ORRA-0231_EaveExtension_ValleyCorner_2m | companion | 2.33 x 2.33 x 1.11 | 2 x 2 x 0 | 5,278 | 2 | inner corner of the two wall heads |
| ORRA-0232_RidgeJoint_Hip | companion | 2.36 x 2.36 x 1.97 | 2 x 2 x 1.5 | 1,140 | 1 | foot of the hip, on the outer corner of the two wall heads |
| ORRA-0730_RoofCorner_Cut1m | companion | 2.8 x 2.8 x 2.63 | 2 x 2 x 1.5 | 13,666 | 3 | grid point of the outer corner that is cut off, at the wall head; same place as the angled wall below |
| ORRA-0230_RoofCorner_Cut2m | companion | 2.86 x 2.86 x 2.63 | 2 x 2 x 1.5 | 9,436 | 1 | grid point of the outer corner that is cut off, at the wall head; same place as the angled wall below |
| ORRA-1230_RoofCorner_Cut4m | companion | 4.86 x 4.86 x 4.13 | 4 x 4 x 3 | 21,319 | 1 | grid point of the outer corner that is cut off, at the wall head; same place as the angled wall below |
| ORRA-0225_InnerWall_200 | companion | 2 x 0.22 x 2.96 | 2 x 0 x 3 | 2,230 | 2 | grid point, middle of the wall's thickness, floor level |
| ORRA-0225_InnerWall_184 | companion | 1.84 x 0.22 x 2.96 | 2 x 0 x 3 | 2,324 | 2 | grid point at the wall that it starts from, middle of the wall's thickness, floor level |
| ORRA-0225_InnerWall_170 | companion | 1.71 x 0.22 x 2.96 | 2 x 0 x 3 | 2,258 | 2 | grid point at the wall that it starts from, middle of the wall's thickness, floor level |
| ORRA-0228_InnerDoorWall_184 | companion | 1.84 x 0.22 x 2.96 | 2 x 0 x 3 | 2,916 | 4 | grid point at the wall that it starts from, middle of the wall's thickness, floor level |
| ORRA-0228_InnerDoorWall_170 | companion | 1.71 x 0.22 x 2.96 | 2 x 0 x 3 | 3,012 | 4 | grid point at the wall that it starts from, middle of the wall's thickness, floor level |
| ORRA-0228_InnerDoorLeaf | companion | 0.92 x 0.17 x 2.07 | one-off | 3,864 | 1 | hinge line on the left, lower edge |
| ORRA-0221_FloorPanel_StairWell_Long | companion | 2 x 4 x 0.26 | 2 x 4 x 3 | 6,794 | 3 | corner of the panel, walking surface |
| ORRA-0221_FloorPanel_StairWell_LongGuard | companion | 1.35 x 3.56 x 1.1 | one-off | 6,352 | 3 | same corner as FloorPanel_StairWell_Long |
| ORRA-0234_BalconyModule_EndRailOpen | companion | 0.09 x 0.39 x 1.15 | one-off | 607 | 1 | wall face at the grid point, walking surface |
| ORRA-1234_BalconyModule_GalleryEndOpen | companion | 0.09 x 0.98 x 1.19 | one-off | 2,338 | 1 | wall face at the end of the gallery, walking surface |

### Notes per asset

* **ORRA-0231_RoofPanel_HipLeft**: Half of a RoofPanel_2m, cut on the slant: the roof of a front wall whose LEFT end runs up into a hip. Eave 2.00 m, nothing left at the ridge. Rafters, boards and shakes end 6 cm beside the hip; RidgeJoint_Hip covers the gap and brings the hip rafter. Interlocks on the right with RoofPanel_2m. Do not mirror it: the shakes would not fit, use RoofPanel_HipRight.
* **ORRA-0231_RoofPanel_HipRight**: The other half: the hip lies on the RIGHT end of the wall, as seen from the eave. Interlocks on the left with RoofPanel_2m. A hipped end of a house 4 m deep is one HipRight and one HipLeft side by side, turned by 90 degrees.
* **ORRA-0231_RoofPanel_ValleyLeft**: The other side of the same valley, with the valley on the LEFT as seen from its own eave. For the inner corner of an L turn it by -90 degrees and place it 2.00 m behind the corner.
* **ORRA-0231_RoofPanel_ValleyRight**: Half of a RoofPanel_2m for the inner corner of an L-shaped house: nothing at the eave, whole ridge edge, the valley on the RIGHT. Its pivot stands on the inner corner of the two walls. RoofPanel_ValleyGutter lies in the valley, RoofPanel_ValleyLeft on its other side.
* **ORRA-0231_RoofPanel_ValleyGutter**: Lies between RoofPanel_ValleyRight and RoofPanel_ValleyLeft: valley rafter under the two decks and a lead gutter in three lengths that lap downwards, the lowest 5 cm over the lead of the next piece below, and reach 10 cm under the shakes on both sides; 11 cm of lead stay open. Two of them in line serve a wing 8 m deep. EaveExtension_ValleyCorner_2m carries the lead on to the eave.
* **ORRA-0231_EaveExtension_HipCorner**: The eave overhang round the outer corner of a hipped roof, 0.50 x 0.50 m: both eave boards meet on a mitre, the hip rafter shows its end and rests on a strut from the corner. Fits between two EaveExtension_2m, one on each wall; RidgeJoint_Hip goes on above it. It needs a CornerPost or a corner pier below.
* **ORRA-0231_EaveExtension_ValleyCorner_2m**: Eave of an inner corner: replaces the EaveExtension_2m on the last 2.00 m of both walls. The two overhangs meet on the diagonal, the lead of the valley runs out over them and drips free 0.60 m from both walls. The pivot stands on the inner corner; as built one wall runs to the left (-x), the other comes forward (-y). Put a butt or a drain under the outlet.
* **ORRA-0232_RidgeJoint_Hip**: Ridge joint on the slant: hip rafter between the two decks, two cap boards over the cut shakes, half-round log and two yokes like RidgeJoint_2m. It runs over the diagonal of a grid square, 3.20 m long; two in line serve a house 8 m deep. Its caps lie 3 to 6 mm lower than those of the ridge, so hips, valleys and ridges may meet in one point without a special piece. Turn it by 90 degrees for the other corners.
* **ORRA-0730_RoofCorner_Cut1m**: Roof and eave over a corner cut off by 1.00 m (AngledCorner_Small 0730). Fills the whole grid square: a small facet of 1.41 m at the eave, one metre of ordinary roof with its eave on each side, and the hip that goes on from the point of the facet. Its neighbours start on the next grid line. Only for a hipped roof.
* **ORRA-0230_RoofCorner_Cut2m**: Roof and eave over a corner cut off by 2.00 m (AngledCorner_Wall 0230, Bastion 1730, WindFacets 2230, GuardStone 2730). Fills the whole grid square: facet of 46.7 degrees, eave with two struts, and the two hips beside it with their rafters and caps, which reach 17 cm over the shakes of the neighbours. The neighbouring slopes go on with RoofPanel_2m and EaveExtension_2m from the next grid line; RidgeJoint_Hip goes on at the top corner. Only for a hipped roof, not under a gable.
* **ORRA-1230_RoofCorner_Cut4m**: Roof and eave over the wide corner with the bay window (1230), 5.66 m along the slanting wall, up to 3.00 m above the wall head: for a house 8 m deep. Takes the place of four grid squares. Above the bay the eave has a narrow board and flat lookouts instead of rafter tails; it stays 2 cm clear of the lead roof of the bay. The neighbours are ordinary panels in two rows. Only for a hipped roof.
* **ORRA-0225_InnerWall_200**: Inner wall over a whole grid length, 0.16 m thick, oak frame with plaster, finished on both sides: middle part of a cross wall in a house 6 m deep or more, or a wall along the house. Its middle line lies on the grid; the plate on top takes in the edge beams of the floors above on both sides.
* **ORRA-0225_InnerWall_184**: Inner wall from a TIMBER outer wall (0.16 m thick) to the next grid line, 1.84 m long. Two of them, one mirrored (scale X = -1), close a house 4 m deep. Its middle line lies on the grid; the plate on top takes in the edge beams of the floors above on both sides.
* **ORRA-0225_InnerWall_170**: Inner wall from a STONE outer wall (0.30 m thick) to the next grid line, 1.70 m long. For the other end mirror it (scale X = -1). Its middle line lies on the grid; the plate on top takes in the edge beams of the floors above on both sides.
* **ORRA-0228_InnerDoorWall_184**: The same wall with a doorway, for TIMBER outer walls. Clear opening 0.89 x 2.09 m between the stops. InnerDoorLeaf hangs on the point hinge and opens towards -Y. Its middle line lies on the grid; the plate on top takes in the edge beams of the floors above on both sides.
* **ORRA-0228_InnerDoorWall_170**: The same wall with a doorway, for STONE outer walls. Clear opening 0.89 x 2.09 m between the stops. InnerDoorLeaf hangs on the point hinge and opens towards -Y. Its middle line lies on the grid; the plate on top takes in the edge beams of the floors above on both sides.
* **ORRA-0228_InnerDoorLeaf**: Framed door with four raised panels on each side, 0.90 x 2.07 m, painted, with iron knobs. Place it on the point hinge of an InnerDoorWall; it turns from 0 to 165 degrees (Blender: yaw 0 to -165 degrees, Unreal: 0 to +165). Open by 90 degrees it leaves 0.86 m clear.
* **ORRA-0221_FloorPanel_StairWell_Long**: Floor of 2 x 4 m with an opening of 1.19 x 3.50 m for a stair that one can walk up: two StairModule_2m in line below it, the first with its foot at (0.50, 0, -3.00), the second at (0.50, 2.00, -1.50), both with StairModule_Rail on both sides (right side: mirrored, at x = 1.50). The stair arrives on the edge y = 4.00, so an ordinary floor panel must follow there. Takes the place of two FloorPanel_2m.
* **ORRA-0221_FloorPanel_StairWell_LongGuard**: Guard rail round three sides of the long opening, 1.05 m high, open where the stair arrives. Place it at the origin of the floor.
* **ORRA-0234_BalconyModule_EndRailOpen**: End railing of a balcony 1.50 m deep with a way through of 1.00 m next to the wall: for a StairModule_2m that arrives at the side, a bridge or the next house. Stands at the left end; for the right end mirror it (scale X = -1) at the last grid point.
* **ORRA-1234_BalconyModule_GalleryEndOpen**: End rail of the iron gallery (2.00 m deep) with a way through of 1.00 m next to the wall. Stands inside the grid line at the left end; mirror it (scale X = -1) for the right end.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 12 passed clean, 9 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0231_RoofPanel_ValleyLeft: pivot: origin is 0.213 m outside the bounds
* ORRA-0231_RoofPanel_ValleyRight: pivot: origin is 0.216 m outside the bounds
* ORRA-0225_InnerWall_184: pivot: origin is 0.157 m outside the bounds
* ORRA-0225_InnerWall_170: pivot: origin is 0.291 m outside the bounds
* ORRA-0228_InnerDoorWall_184: pivot: origin is 0.157 m outside the bounds
* ORRA-0228_InnerDoorWall_170: pivot: origin is 0.292 m outside the bounds
* ORRA-0221_FloorPanel_StairWell_LongGuard: pivot: origin is 0.419 m outside the bounds
* ORRA-0234_BalconyModule_EndRailOpen: pivot: origin is 1.002 m outside the bounds
* ORRA-1234_BalconyModule_GalleryEndOpen: pivot: origin is 0.971 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Shared materials
Only shared materials, no new one and no new tint: `M_BM_TimberWeathered`, `M_BM_TimberEndGrain`, `M_BM_JointGrit`, `M_BM_CastIron`, `M_BM_LimePlaster`, `M_BM_LeadSheet`, `M_BM_IronPaintGreen` and the sage green tint of `M_BM_PaintedTimber` that the kit doors already have. Import each texture name once into one shared folder. All materials are opaque and one-sided. `T_BM_Moss` lies in `textures/` without a slot of its own: the master material blends it in where the green vertex colour asks for moss, here at the roofs. The manifest checker therefore names these three files as unlisted.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of Batch_018 and Batch_034. Ground, sky and figure are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the houses and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** hips, valleys, corners and eaves of the three houses were put together on their connection points: 9, 16 and 23 joints, widest gap 0.00 mm between the points. Inside the pieces boards end 0.8 mm before the joint line, as everywhere in the kit; the lead of the valley laps over it.
* **Overlaps:** every pair of collision bodies in the three houses was compared (149, 127 and 64 pieces). None stand in each other; those that overlap are meant to, such as posts in wall ends and roof slabs on gables.
* **Joints seen close:** no new piece has a visible face in one plane with a neighbour. The test lists some pairs in the two larger houses; they belong to finished pieces of Batch_018 (undersides of stone walls, mortar behind stones, and 31 cm2 where the gable `0229` stands on the wall `0225`).
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches every target: 5 of 5 in the L-shaped house, 6 of 6 in the hipped house, 2 of 2 in the house with cut corners. In the hipped house the balcony door is shut, so the upper floor is reached over the inner stair and through the stair well. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 21 of 21 pieces face outward. No piece has open ends or a place where one sees into a body, except the hidden backs of the panels inside the door leaf and the shafts of pegs and nails.
* **Files:** every FBX was imported again into an empty Blender scene: 21 files, no failure. Notices concern the origin, which lies outside the body on purpose: at roof pieces it is the corner of the walls at the height of the wall head. Results per piece are in `validation/`.
* **What the checks and pictures found and what was corrected before delivery:** boards cut at a slant through their sawn end stayed open, lids then stood 1 mm beside their boards; the row of shakes near the top of the 4 m corner was missing; the lead of the valley met the lead of the eave in a straight joint instead of lapping over it; the sawn ends of the hip log and cap boards showed long grain; the two eave boards of the inner corner left a slit; light came through beside the end rails; an open inner door blocked the front door of the hipped house.

## Known weak points
* Nothing here has been seen in Unreal.
* **Only this roof pitch, only right angles.** There is no hip or valley for other pitches, no valley into a lower roof and no dormer.
* **Hip and valley rows carry the plain shake roof only.** The other coverings of the kit (skylight 1231, step cheek 1731, stone weights 2231, spliced tails 2731) meet them only over an ordinary panel in between.
* **No roof over the corners 1230 with a gable**, and none for a 4 m cut corner on a house less than 8 m deep.
* **The hulls of the roof pieces are simple slabs.** They keep a character on the roof surface but do not follow caps, struts or gutter.
* **Inner walls stand on the grid line.** A stair or a door right behind the wall can be blocked by its thickness; the walk test found one such place in the first layout of the hipped house.
* **The bay window corner `ORRA-1230_AngledCorner_BayWindow` (Batch_034) had an open slit of 4 cm on both sides of the bay**, seen from inside. The fault lay in that piece and is repaired there; use the current Batch_034.
* **Two equal panels side by side show the same boards**, as everywhere in the kit.
* **Two roofs over cut corners directly side by side do not work** when both are `RoofCorner_Cut2m` or `Cut4m`: each brings the same hip caps, so up to 3,090 cm2 lie in one plane and would flicker. Keep a roof panel between them. `RoofCorner_Cut1m` may stand beside any of them.
* **`FloorPanel_StairWell_Long`** has its edge boards in one plane with the wall heads of 0730, 1224, 1227 and 2724 (up to 155 cm2) on the side x0. On all other walls it fits.
* Since 2026-12-28 the assembler of `tools/J_construction_kit` knows these pieces and refuses such pairs; three of its examples use them (`hipped_house`, `l_house`, `corner_house`).
* **Sizes are rules of thumb.** Rafters, beams and struts were chosen for plausible proportions, nothing was calculated.
