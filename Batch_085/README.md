# Batch_085 - Washing street and bakery

Pieces for the street concept picture: the public wash place with its arcade and long trough on the left, the bakery with its open counter on the right, worn paving between them, narrow steps beside the bakery, old stone houses down the slope. **22 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Wash place
All positions are in the axes of the arcade. Its front looks to -Y, its left end is at x = 0.

| Piece | Place at | What it is |
|---|---|---|
| `1241_WashArcade_TwoArches` | 0, 0, 0 | wall pier with the water pipe, then two round arches of 2.43 m; both sides finished |
| `1241_WashArcade_Parapet` | x = 1.50 or 4.55 | low wall that closes the foot of one arch, coping worn hollow |
| `1241_WashTrough_6m` | -3.25, 0, 0 | long trough with a rounded, hollowed kerb and two rubbing stones |
| `1241_WashTrough_Water6m` | same as the trough | the water in it, with rings and foam under the spouts |
| `1241_WashRiser_RedWheel` | 0.75, 0, 0 | copper main with flanged valve, red hand wheel and two spouts |
| `1241_WashRiser_Streams` | same as the riser | the two jets of water |

From older batches: `0277_WashLine_ThreeSheets` at (1.50, 0.52, 2.62) hangs in the arch, `0320_WashBasket_HeapedLinen` stands in front.

## 2. Bakery
Positions in the axes of the bakery front.

| Piece | Place at | What it is |
|---|---|---|
| `1063_BakeryFront_TealOven` | 0, 0, 0 | timber front with an open serving counter, and the room behind it: shelves, kneading table, lamps, brick oven with a fire |
| `1063_BakeryHouse_StoneBrick` | -0.95, 0, 0 | the house around it; its shop opening is left free for the front |
| `1073_BakeryAwning_SaggingCanvas` | 2.80, 0, 2.76 | cream awning, the cloth sags between its bars |
| `1288_BakeryLoaves_FlouredRow` | 1.72, 0.10, 1.08 | five loaves on the counter |
| `1284_BakeryTowel_BlueStripes` | 2.45, 0, 1.08 | towel over the edge of the counter |

There is no door in this front; customers stay outside. Embers and lamps glow. Put a warm, flickering point light at (0.10, 1.31, 1.35) in the oven and two steady ones at the lamps (2.15, 1.35, 2.0) and (4.30, 1.25, 2.0).

## 3. Paving
Slabs in uneven courses along X, with open, mossy joints.

| Piece | Repeats | What it is |
|---|---|---|
| `0101_WornSlabs_Street4x4` | X and Y, 4 m | the plain field |
| `0601_WornSlabs_Street4x4_SettMend` | X and Y, 4 m | the same field with a mend in small setts; edges are the same, so both can be mixed |
| `0102_WornFootway_RoundedKerb4m` | X, 4 m | raised footway 1.70 m deep with a worn kerb, 0.10 m high |
| `0110_WornRunnel_4m` | X, 4 m | shallow stone channel, 0.84 m wide and 60 mm deep; can be driven over |
| `0110_WornRunnel_Water4m` | X, 4 m | its water; move the normal map along +X, about 0.5 m a second |
| `1103_WornSlabs_TramTrack4m` | X, 4 m | grooved rails with worn slabs, 2.40 m wide, gauge 0.76 m |

Turn a row by 180 degrees to hide the repeat. `0111_DrainGrate` fits at the end of the channel.

## 4. Houses
Closed shells, **not enterable**. The two street sides (S and E) are laid block by block, the back sides carry the same stone as a texture: turn a house so that S and E face the street.

| Piece | Triangles | What it is |
|---|---|---|
| `1063_BakeryHouse_StoneBrick` | 163,420 | stone below, brick above, wide chimney of the oven |
| `1008_OldCornerHouse_BalconyClayHip` | 139,638 | corner house with a stone balcony and a hipped clay roof |
| `1007_OldNarrowHouse_SlateHip` | 103,438 | narrow house with a slate roof |
| `1009_OldGableHouse_ThreeStorey` | 163,450 | tall gable house for the second row |

All four are above the guide value of 100,000 triangles, because roof tiles and corner stones are modelled one by one. Use them with Nanite only.

## 5. Steps and cart
`1120_LaneSteps_NarrowBlackRails_1m9`: eleven worn treads, 1.02 m clear width, 1.89 m up, side walls of town stone, black iron rails with rolled ends. The side walls reach 0.47 m below the lowest step, so it can stand on a falling street. Pivot: middle of the lowest front edge; the flight climbs towards +X. It is the narrow sister of `1120_LaneSteps_IronRails_2m45` in Batch_084.

`0401_MelonCart_DarkPlanks`: heavy cart of dark planks. `0401_HandcartLoad_Melons` of Batch_074 fits into it at the same place and yaw.

## 6. The layout
`validation/scenes/street/` holds the street of the concept picture as a layout file with positions of all 86 pieces (2,683,803 triangles); `previews/_assembly_street_*.png` are its pictures. It replaces the street of Batch_084. What still differs from the concept picture:

* **Light:** the concept picture has warm light on the wash place and strong contrast. With one low sun on the right, the wash place lies in shade here and the stone looks greyer.
* **Life:** there are no people, no smoke over the roofs and fewer plants on the houses. The library has no people.
* **Distance:** behind the tram the street is much shorter. The far row of houses and the glasshouse at its end are only hinted at.
* **Water:** the runnel looks dark and muddy instead of glittering. That is the stand-in water, not the mesh.
* **Bakery:** the two shop windows beside the counter are narrower than in the picture, and the fire in the oven is weaker.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1063_BakeryHouse_StoneBrick | companion | 8.27 x 9.37 x 10.38 | one-off | 163,420 | 22 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1008_OldCornerHouse_BalconyClayHip | companion | 9.96 x 8.81 x 9.53 | one-off | 139,638 | 23 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1007_OldNarrowHouse_SlateHip | companion | 6.39 x 9.57 x 9.4 | one-off | 103,438 | 23 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1009_OldGableHouse_ThreeStorey | companion | 8.29 x 9.59 x 11.68 | one-off | 163,450 | 14 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0101_WornSlabs_Street4x4 | companion | 4.66 x 4 x 0.28 | 4 x 4 x 0 | 15,663 | 1 | corner of the field, z = 0 = walking surface; courses run along X |
| ORRA-0601_WornSlabs_Street4x4_SettMend | companion | 4.66 x 4 x 0.28 | 4 x 4 x 0 | 23,507 | 1 | corner of the field, z = 0 = walking surface; courses run along X |
| ORRA-0102_WornFootway_RoundedKerb4m | companion | 5.32 x 1.7 x 0.4 | 4 x 0 x 0 | 7,480 | 1 | start of the run on the street edge of the kerb (y = 0), z = 0 = street level; the footway lies behind it, up to y = 1.70, 0.10 m higher |
| ORRA-0110_WornRunnel_4m | companion | 4.75 x 0.84 x 0.3 | 4 x 0 x 0 | 4,388 | 1 | start of the run on its left edge (y = 0), z = 0 = street level |
| ORRA-0110_WornRunnel_Water4m | companion | 4 x 0.59 x 0.01 | 4 x 0 x 0 | 17,216 | 0 | same origin as ORRA-0110_WornRunnel_4m |
| ORRA-1103_WornSlabs_TramTrack4m | companion | 5.08 x 2.4 x 0.27 | 4 x 0 x 0 | 5,192 | 1 | start of the run on its left edge (y = 0), z = 0 = walking surface = rail head; track centre at y = 1.20 |
| ORRA-1063_BakeryFront_TealOven | companion | 6.47 x 3.44 x 3.67 | 5.6 x 0 x 3.25 | 100,704 | 10 | left end of the 5.60 m wall opening on the wall face (front faces -Y), z = 0 = shop floor; the street side stands 0.18 m lower |
| ORRA-1073_BakeryAwning_SaggingCanvas | companion | 4.87 x 1.47 x 1.16 | one-off | 16,788 | 1 | middle of the awning on the wall face at the height of the roller |
| ORRA-1288_BakeryLoaves_FlouredRow | companion | 1.83 x 0.68 x 0.21 | one-off | 15,630 | 1 | under the first loaf on the counter; the row runs along +X |
| ORRA-1284_BakeryTowel_BlueStripes | companion | 0.44 x 0.29 x 0.57 | one-off | 3,516 | 0 | middle of the towel on the counter top; the street edge of the counter lies at y = -0.155 |
| ORRA-1241_WashArcade_TwoArches | companion | 7.69 x 0.81 x 4.78 | 7.6 x 0 x 0 | 40,430 | 17 | left end of the wall pier, front face y = 0 (faces -Y), body back to y = 0.60, z = 0 = paving |
| ORRA-1241_WashArcade_Parapet | companion | 2.43 x 0.47 x 1.41 | 2.43 x 0 x 0 | 3,240 | 1 | left end between the piers, z = 0 = paving; same y = 0 as the arcade |
| ORRA-1241_WashTrough_6m | companion | 6.01 x 1.71 x 0.95 | 6 x 0 x 0 | 22,756 | 5 | left end of the back edge that stands against the wall (y = 0); the trough lies in front of it, z = 0 = paving |
| ORRA-1241_WashTrough_Water6m | companion | 5.38 x 1.11 x 0.02 | one-off | 18,480 | 0 | same origin as ORRA-1241_WashTrough_6m |
| ORRA-1241_WashRiser_RedWheel | companion | 1.71 x 0.57 x 3.71 | one-off | 19,696 | 5 | on the wall face below the riser (faces -Y), z = 0 = paving |
| ORRA-1241_WashRiser_Streams | companion | 0.84 x 0.13 x 0.42 | one-off | 4,712 | 0 | same origin as ORRA-1241_WashRiser_RedWheel |
| ORRA-0401_MelonCart_DarkPlanks | companion | 2.1 x 1.37 x 1.06 | one-off | 40,044 | 10 | on the ground under the axle; the push hoop points to +X |
| ORRA-1120_LaneSteps_NarrowBlackRails_1m9 | companion | 4.33 x 1.63 x 3.38 | 4.29 x 0 x 1.89 | 82,646 | 17 | middle of the lowest step's front edge on the street; the flight climbs towards +X |

### Notes per asset

* **ORRA-1063_BakeryHouse_StoneBrick**: Closed shell, NOT enterable. Bakery house: stone below, the upper street side mended in brick between the old stones, teal louvred shutters, hipped clay roof, wide brick chimney of the oven. The shop opening (5.60 x 3.25 m, its left end at x = 0.95) is open: put ORRA-1063_BakeryFront_TealOven at (0.95, 0, 0) into it, that mesh brings the room and the oven. About 163k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1008_OldCornerHouse_BalconyClayHip**: Closed shell, NOT enterable. Old corner house: walls laid block by block on the two street sides (S and E) with corner stones that turn the corner, the other sides carry the same stone as a texture; stone balcony with an iron rail on scrolled brackets; teal louvred shutters; hipped clay roof. Flower pots and climbers are separate meshes. About 140k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1007_OldNarrowHouse_SlateHip**: Closed shell, NOT enterable. Narrow old house: block-laid street sides (S and E), hipped slate roof, broad brick chimney, balcony on the lane side. About 103k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1009_OldGableHouse_ThreeStorey**: Closed shell, NOT enterable. Tall old house for the second row: block-laid gable side S and long side E, the other sides textured; low clay gable, three chimneys. About 163k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0101_WornSlabs_Street4x4**: Old street of worn slabs in uneven courses along X, open mossy joints, a slab split here and there. 4 x 4 m; repeats in X and Y. The plain field and the mended one have the same courses and the same slabs on their edges, so they can be mixed; turn a row by 180 degrees to hide the repeat.
* **ORRA-0601_WornSlabs_Street4x4_SettMend**: Old street of worn slabs in uneven courses along X, open mossy joints, a slab split here and there. 4 x 4 m; repeats in X and Y. With a mend in small setts where the slabs were taken up. The plain field and the mended one have the same courses and the same slabs on their edges, so they can be mixed; turn a row by 180 degrees to hide the repeat.
* **ORRA-0102_WornFootway_RoundedKerb4m**: Raised footway in front of the shops: long kerb stones with a worn, rounded edge, slabs behind them. 4 m long, 1.70 m deep, kerb 0.10 m. Repeats along X.
* **ORRA-0110_WornRunnel_4m**: Shallow stone runnel across or along the street: four courses of narrow slabs laid to a dish 0.84 m wide and 60 mm deep, easy to step over and to drive through. Repeats along X. ORRA-0110_WornRunnel_Water4m is its water; ORRA-0111_DrainGrate fits at its end.
* **ORRA-0110_WornRunnel_Water4m**: Water running in the stone runnel ORRA-0110_WornRunnel_4m, about 25 mm deep in the middle. Repeats every 4 m; move the normal map along +X in the material (0.5 m a second).
* **ORRA-1103_WornSlabs_TramTrack4m**: Tram track in the slab street: grooved rails, long worn slabs between and beside them. 4 m long, 2.40 m wide. Repeats along X; joins ORRA-0101_WornSlabs_Street4x4 along both sides.
* **ORRA-1063_BakeryFront_TealOven**: Whole bakery front for the 5.60 x 3.25 m opening of ORRA-1063_BakeryHouse_StoneBrick: stone footing, teal pilasters, panelled counter front, open serving counter 2.84 m wide, two fixed lights with 2 x 4 panes and loaves on boards, blank fascia with a timber ledge, and the room behind it (3.1 m deep) with floor, ceiling beams, shelves, a kneading table, two lamps and, on the end wall, a brick oven with embers and flames that looks along the counter, so that it is seen from the street at a slant. The customers stay outside: there is no door in this front. Ember and lamp material glow; put a warm point light at (0.10, 1.31, 1.35) in the oven (flickering) and at both lamps (2.15, 1.35, 2.0), (4.30, 1.25, 2.0). See-through panes: Nanite off, 2 automatic LODs: see-through glass (UNREAL_IMPORT.md, 4c).
* **ORRA-1073_BakeryAwning_SaggingCanvas**: Old cream canvas awning, 4.70 m wide, reach 1.40 m: the cloth sags between its bars, short side pieces, plain valance, two iron arms with stays. Place at (2.80, 0, 2.76) of ORRA-1063_BakeryFront_TealOven. Lower edge of the valance 1.90 m above the shop floor; where the pavement lies 0.18 m lower a figure of 2.05 m passes under it.
* **ORRA-1288_BakeryLoaves_FlouredRow**: Five heavy country loaves with flour rings and open scores, laid as a row for the serving counter of ORRA-1063_BakeryFront_TealOven: place at (1.72, 0.10, 1.08) of the front.
* **ORRA-1284_BakeryTowel_BlueStripes**: Linen kitchen towel with three blue stripes, thrown over the edge of the counter. Place at (2.45, 0, 1.08) of ORRA-1063_BakeryFront_TealOven.
* **ORRA-1241_WashArcade_TwoArches**: Arcade of the wash place, 7.60 m long: a wall pier 1.50 m wide that carries the water pipe, then two round arches of 2.43 m clear width on square piers with capitals, 4.54 m high. Both sides are finished. ORRA-1241_WashArcade_Parapet closes the foot of one arch (x = 1.50, 4.55).
* **ORRA-1241_WashArcade_Parapet**: Low wall between two piers of ORRA-1241_WashArcade_TwoArches, 2.43 m long, 1.17 m high, coping worn hollow where people lean. Place at x = 1.50 or 4.55 of the arcade.
* **ORRA-1241_WashTrough_6m**: Long public wash trough, 6.00 x 1.62 m, kerb 0.66 m high: heavy kerb blocks rounded and hollowed by use, two sloping rubbing stones inside, iron overflow at the right end. Water is a separate mesh: ORRA-1241_WashTrough_Water6m, same origin.
* **ORRA-1241_WashTrough_Water6m**: Water in the wash trough, 0.44 m deep, with rings and foam under the two spouts of ORRA-1241_WashRiser_RedWheel (riser at x = 4.00 of the trough).
* **ORRA-1241_WashRiser_RedWheel**: Copper water main of the wash place: riser with a flanged valve and a red hand wheel, large elbow, pipe along the wall with two brass spouts at x = 0.67 and 1.37. Place at (0.75, 0, 0) of ORRA-1241_WashArcade_TwoArches with ORRA-1241_WashTrough_6m at (-3.25, 0, 0): the foot of the pipe stands on the back kerb of the trough. Running water is ORRA-1241_WashRiser_Streams, same origin.
* **ORRA-1241_WashRiser_Streams**: Water that runs from the two spouts into the trough, drop 0.40 m, with a few drops where it lands. Move the texture along +U (2 m a second).
* **ORRA-0401_MelonCart_DarkPlanks**: Heavy old market cart of dark planks with bolted posts and corner irons, ten-spoked wheels, two standing legs and a bent iron push hoop with a wooden grip. Burlap lies over the lowered end board. The melons of ORRA-0401_HandcartLoad_Melons (Batch_074) fit in it: same place, same yaw.
* **ORRA-1120_LaneSteps_NarrowBlackRails_1m9**: Narrow steps between the bakery and the next house: 11 rises of 17.2 cm, 1.89 m up, 1.02 m clear width, treads worn hollow, side walls of town stone that reach 0.47 m below the lowest step, so that the flight can stand on a falling street, black iron rails with rolled ends. A wider flight of the same build is ORRA-1120_LaneSteps_IronRails_2m45 in Batch_084.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_CountryLoaves | 0.7 | 2048 px |  |
| M_BM_EmberGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_FlouredCrust | 0.45 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_IronPaintGreen_ValveRed | 1.0 | 1024 px | 3.1 x 0.3 x 0.26, everywhere |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_OldMortar | 4.0 | 2048 px | 0.4 x 0.345 x 0.275, everywhere |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintedTimber_TownTeal | 1.0 | 1024 px | 0.05 x 0.15 x 0.145, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SettCalm | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StripedTowel | 0.6 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_OldDark | 2.0 | 2048 px | 0.4 x 0.315 x 0.265, everywhere |
| M_BM_TownMasonry | 4.0 | 2048 px |  |
| M_BM_TownStone | 2.0 | 2048 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WornSlab | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 18 passed clean, 4 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0110_WornRunnel_Water4m: pivot: origin is 0.124 m outside the bounds
* ORRA-1241_WashArcade_Parapet: pivot: origin is 0.066 m outside the bounds
* ORRA-1241_WashTrough_Water6m: pivot: origin is 0.494 m outside the bounds
* ORRA-1241_WashRiser_Streams: pivot: origin is 0.587 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_PaneGlass` is clear glass (translucent in Unreal). `M_BM_LampGlow` and the embers are emissive.
* The water meshes need a water material of the game; the textures here are a stand-in.
* Cloth and leaves are two-sided and need no opacity mask.
* New tints, that is the plain material times a colour: `M_BM_PaintedTimber_TownTeal`, `M_BM_LimePlaster_OldMortar`, `M_BM_IronPaintGreen_ValveRed`, `M_BM_TimberWeathered_OldDark`. The values are in `shared/MATERIAL_TINTS.csv`.
* `M_BM_CountryLoaves` is new: crust, flour and cuts of the five loaves. The texture fits these loaves only.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_street_*.png` are Blender renders with stand-in water, haze and ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 22 files, 18 without a remark, 4 with a notice (origin outside the body, on purpose: runnel water, wash-trough water, spouts and arcade parapet are placed at the origin of the piece they belong to), no failure.
* **Direction of the faces:** 22 of 22 as meant.
* **Faces in the same plane:** two files. On the slate roof of `1007` two slates share a plane on 18 cm2. On `1103_WornSlabs_TramTrack4m` the end faces of the rails do (4 places, 20 cm2 in all); the next length covers them.
* **Looking in from outside:** 21 of 22 closed. In `1063_BakeryHouse_StoneBrick` 0.58 % of the view rays meet the back of a side wall, through the shop opening that is left free. With `1063_BakeryFront_TealOven` in place that opening is filled.
* **Wrong corners in flat faces:** six of 337 faces have a slight inward corner, all on the walls of the four houses, at most 10 mm deep. An engine may cut such a face into triangles that stick out by that much; nobody will see it from the street.
* **Grain across the wood:** none in 9 long boards.
* **The layout (corrected after delivery):** this line used to say that no two pieces stand in each other by accident. **That had not been tested:** the layout allowed every pair to overlap, the same mistake as in Batch_079 and Batch_080. Tested again with each intended kind of overlap named, one real fault came out: the melon cart stood 33 cm inside the front of the bakery and 8 cm in the kerb. It now stands 0.77 m further out, and the picture was rendered again. 58 pairs still overlap, all of a named kind: walls, steps, troughs and kerbs bedded in the paving, the shop front let into the house, and the like (the list `MEANT` in `scenes.py`). One of them you may notice: the two runs of paving, 10 degrees apart, overlap in a row of wedges up to 1.3 m wide. The stones of the two runs do not line up there; mostly their heights differ by up to 12 cm, so whichever lies higher covers the other. Cut the wedge or cover the seam with a row of kerb stones if the player comes close. Neighbouring slab pieces of one run also share a strip about 0.4 m wide along their joint, on purpose: the stones that cross the joint are in both pieces, at the same place. The five measured joints of the paving meet with 0.00 mm between them. `tools/placement/ground_check.py` compared the plants and stones with the ground: only the two plane boughs that frame the picture hang free, on purpose. The layout itself was not walked through.

## Known weak points

* **The picture is still not the concept picture.** Section 6 says where it differs.
* The four houses have 103,000 to 163,000 triangles and no lighter levels. In a row of houses that adds up. For the second row take the houses with textured walls of the other batches.
* The houses cannot be entered. The bakery room is a room to look into: 100,000 triangles, no way in, and its back side is only made to be seen from the counter.
* The slabs repeat every 4 m. On a wide square one sees that; mix in the mended field and turn rows.
* The trough, the riser and the streams only fit each other. The streams end at the water level of `1241_WashTrough_Water6m`.
* The pictures of the pieces below ground level (runnel water, trough water) are shown without a surrounding street.
* Nobody has measured what the layout costs in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.

## Corrections

**29 December 2026.** `1063_BakeryFront_TealOven`: small parts ended a few millimetres to centimetres short of what carries them. They touch now. Meshes and previews of this piece are new; pivots, module sizes and materials are unchanged.
