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

