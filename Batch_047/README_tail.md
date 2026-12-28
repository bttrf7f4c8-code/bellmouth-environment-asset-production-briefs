## Moving parts

Ranges are free from 0 to the value given, in the opening named above.

| Part | Movement | Range (tested) |
|---|---|---|
| CourtDoor_LowerLeaf, _UpperLeaf (1541) | about Z, outwards; upper leaf first | 0 to -110, 0 to -125 degrees |
| SlattedYardDoor_LeafLeft, _LeafRight (1542) | about Z, outwards; left leaf first | 0 to -105, 0 to +105 |
| TiledArchDoor_Leaf (1543) | about Z, inwards | 0 to +100 |
| BenchHatch_Lid (1544), two pieces | about X | 0 to -62 |
| GlazedSlidingDoor_Leaf (1545), two pieces | along X | 0.97 m each |
| ServingWindow_Counter (1548) | about X | 0 (counter) to +88 (shut) |
| ServingWindow shutters (1548) | about Z | left 0 to -174, right 0 to +174 |
| FoldingShopWindow leaves (1549) | about Z; second leaf on the `fold` point of the first | first 0 to -90, second 0 to +180 |
| InwardCasement leaves (1553) | about Z, inwards | left 0 to +110, right 0 to -110 |
| PushOutLouver_Screen (1556) | about X, with two props | 0 to -35 |
| RoofLantern_Flap (1558) | about X | 0 to -50 |
| FretTransom_TurnPanel (1560) | about Z | 0 to 90 |
| StormDoor_Leaf (2041), SprayArchDoor_Leaf (2043) | about Z, outwards | 0 to -110, 0 to -95 |
| SeaGateDoors leaves (2042) | about Z, outwards; left leaf first, flood boards out | 0 to -108, 0 to +108 |
| BattenedHatch_Cover (2044), two pieces | lifts out | |
| ClinkerSlider_Leaf (2045), HalfRebuiltSlider_Leaf (2545) | along +X | 1.50 m, 2.15 m |
| HauledShutter_Leaf (2048) | along +Z | 1.01 m |
| StormBoardShop_Board (2049), three pieces | right end into the deeper slot, then 58 mm back to the left | |
| DeadlightWindow_Lid (2051) | about Z | 0 to -165 |
| StormCasement_StormSash (2053) | about X on its two hooks | 0 to -30, or lift off |
| CopperLouver_Blade (2056), six pieces | about X, all together | 0 (shut) to -75 (open) |
| HoodedTransom_Flap (2060) | about X, inwards | 0 to -25 |
| PatchedPlankDoor_Leaf (2541) | about Z, outwards | 0 to -110 |
| MendedWarehouseDoor leaves (2542) | about Z, outwards; left leaf first | 0 to -105, 0 to +105 |
| RestoredArchDoor_Leaf (2543) | about Z, inwards | 0 to +100 |
| ReboardedHatch leaves (2544) | pitched 7 degrees with the kerb, then about their own Y; left leaf first | 0 to -100, 0 to +100 |
| ResizedKitchenWindow leaves (2548), MendedCasement leaves (2553) | about Z, outwards; old leaf first | 0 to -95, 0 to +95 |
| MendedBlind blades (2556), fourteen pieces | about X | 0 (shut) to -80 (open) |
| RehungTransom_Sash (2560) | about X, outwards at the foot | 0 to -35 |

## Hanging the shutters

Hinge line: 5 mm outside the edge of the opening, 52 mm in front of the wall, leaf origin 16 mm above the sill, as in Batches 008 and 022. The leaves hang on `ORRA-0054_Shutter_Pintle` (Batch_008) or
`ORRA-0554_FoldShutter_WallPin` (Batch_022), two per leaf at the heights `pin_low` and `pin_high` of the manifest. Pins are not part of this batch. Angles: 1554 +-174, 1555 +-170, 2054 +-176, 2554 +-176,
2555 +-170 degrees lay the leaves on the wall. 2055 is meant to stay shut behind its bar.

## Glass

* Follow `UNREAL_IMPORT.md`, section 4c. Small panes use `M_BM_WindowGlass`, large clear ones `M_BM_PaneGlass`, coloured ones `M_BM_GlassSeaGreen` and `M_BM_GlassAmber`. With Nanite on, use the opaque
  dark version. Where the room behind is open to the player, use the see-through version and turn Nanite off for that mesh.
* The notes in the manifest say for which meshes the clear version is meant: the sliding door, folding window, roof glass, storm sash and similar.
* There is no room, curtain or display behind any window.

## Tests of the finished FBX files

`python fit_test.py` sets every frame into a wall opening of the named size and moves every part through its range against the finished files; it needs `bpy` and `tools/` beside this folder. Report:
`validation/fit_report.json`. `python loose_parts.py` lists parts that touch nothing (run it from the folder above).

* **Moving parts:** all ranges in the table above are free. SeaGateDoors can be turned a little further, to 118 degrees, but between 108 and 118 degrees the drip board grazes the guides of the flood boards at a few
  points.
* **Light:** straight rays through every closed set. What is left are single points at the corners of mouldings and the gaps left on purpose: the slats of 1542, the holes of 1555, the open pieces 1546, 2046
  and 2546, the blinds.
* **Orientation:** every surface of all 119 meshes faces outwards.
* **FBX check:** 119 files read back, 0 errors. Remaining warnings: 15 pivots lie up to 3 cm outside their mesh because they sit on the hinge or slide line, the origin of the frame of 1560 is the sill of the opening
  (8 cm below its lowest point), a rope coil in 2048 crosses itself, and 7 thin ropes use the rope texture at a finer scale than its tile size.
* **Set into the wall on purpose:** the rim tiles of 1541 and 1543 (up to 8 mm), the frames of 2052 and 2543 (under 1 mm against a stone surround), the sill stones of 2548 and the foot stones of 2552.
* **Loose parts:** what the script still names touches a wall, the paving or a moving part, which are not in its own mesh.

## Known weak points

* Nothing here has been seen in Unreal. Nanite, collision, glass and frame cost are untested there.
* The plants of 1547, 1557, 2057 and 2557 are part of their mesh and always the same.
* The heaviest meshes are the woven guard of 2052 (25,268 triangles), 1547 (18,830) and 1552 (18,778). All others stay under 15,000.
* 1548: hide or detach the chains when the counter is turned up; they are part of the counter mesh and do not fold.
* 1549: the second leaf hangs on the first, so the pair needs two linked turns.
* 1556, 2056 and 2556 need all blades or props to move together; no rig is included.
* 1546: the lamp in the niche is a model without a light source.
* 2044: the canvas is one stiff mesh. Hide it when the hatch is open.
* 2046 has no door leaf. The flood board in it is 0.26 m high: check the step height of the player.
* 2050 catches spray from one side only. Mirror the actor for the other side.
* The stairs under 1544, 2044 and 2544 are only started (0.84, 0.80 and 0.64 m). The cellar below is not modelled.
* The shapes of the carvings (leaf branch, rope, shell) are plain ornament. They carry no meaning in the story of Orra.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2045_ClinkerSlider_Leaf`: the grain of the overlapping boards now runs along each board; before, it ran across. Origin, size, connection points, collision and material names are unchanged.
