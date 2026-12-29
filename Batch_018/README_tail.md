## Tests of the finished FBX files

The tests are part of the folder and can be repeated: `python fit_test.py`, `python snap_test.py`, `python kit_test.py` (they need `bpy`, Batch_008 and `tools/` beside this folder). Reports:
`validation/fit_report.json`, `validation/snap_report.json`, `validation/kit_report.json`.

### Shopfronts

* **Moving parts:** all 23 movements of the table above run free of the fixed part. Some ranges are shorter than you might expect because the longer way hits something; the table shows the tested range.
* **Shop bays:** every bay lies between x = 0 and 4.00 m and ends at a wall head of 2.991 to 3.002 m.
* **Doors of Batch_008:** 0041 in the doorway of 0066 and 0043 in 0068 fit, and both leaves swing free from 0 to 100 degrees.
* **Show case 0079 in a window opening of Batch_005:** 4 mm of play left and right, 15 mm above, bedded 3.5 mm into the sill. **0063** overlaps the wall face by design and hides the edge of the opening.
* **Pilasters** meet only the wall base, the ends of cornices and the canopy of the tea house, as described above.
* **Faces turned the wrong way:** none, by the orientation test.
* **Loose parts** (`loose_parts.py`): what it still names is meant to be so: joints up to 6 mm between boards and stones, the vent grille and the flashing of 0063 and the arm pivots of 0073,
  which sit on the house wall, goods that stand on shelves, and panes in their rebates.
* **Walking** (`validation/walk_report.json`): 0067 passes. **0062 is marked FAIL.** The tool wants at least 0.60 m2 of floor that a body 0.72 m wide can cover. The porch is only 1 m deep and narrows
  towards the doors. On the visible mesh the body covers 0.62 m2, on the collision hulls 0.57 m2. It gets right up to the doors on both. The threshold was not changed to make the test pass.
* **Light through joints:** a scan with straight rays found bright slits of 1 to 7 mm between boards and frames of 25 meshes. They now have thin tongues inside the joint, put in by `seal` in
  `kit_shop.py`. Seen at a slant, joints may still show a point of light. Gaps left on purpose: under the curtain and the counters, and between hood and wall lead of 0063.

### Construction kit, tested as assembled buildings

The three buildings of the pictures `_assembly_kit_house`, `_assembly_kit_upper` and `_assembly_kit_yard` (180 pieces) are put together from the finished files and tested as a whole:

* **Joints:** the ends of timber walls, balconies, store and ridge lie exactly on the grid, floor panels 0.6 mm inside it, stones within 6 mm. Wall heads stop 4 to 5 mm under the next floor. The stair keeps
  9.5 mm of play on each side, and its last step lies 9 mm under the floor above.
* **Flicker:** no two visible faces of neighbouring pieces lie in one plane (limit 0.4 mm).
* **Light:** 12,000 rays from inside each of the two houses: none gets out except through windows and doors.
* **Doors and shutters** move through their range without touching the wall. The only contact is the bolt in its keeper.
* **Walking,** with the doors open: up the ramp into the house (15.1 of 24 m2 reached, 14.5 on the hulls), up two stair modules to the balcony and into the upper storey (9.2 and 8.7 of 16 m2), through the
  gate, into the work bay, and up to the lookout deck. The body is 0.72 m wide, so it never covers the strip along the walls.

## Known weak points

* Nothing here has been seen in Unreal.
* The kit has no inner walls, no ceiling lining and no chimney. Walls show their frame on the inside.
* The kit roofs in this folder work with gables only. Hip, valley and the roofs over the cut corners 0730, 0230 and 1230 are in Batch_075.
* The kit repeats every 2 m. Two equal panels side by side show the same boards; turn or mix panel types on long walls.
* Several rows of the kit need a companion to look finished: corner posts at the wall ends, verges and `RidgeJoint_End` at the gables, end posts at fences and yard walls.
* 0238 and 0239 are open to the weather side. 0239 stands against a wall and has no back.
* There is no room behind the shop windows. See "Glass and light".
* 0062: the doors stop at 75 degrees, because the porch windows stand close to them.
* 0066: the open flaps reach 1.35 m out over the street, with their lower edge 2.16 m above the shop floor (2.31 m above the street).
* 0073: the arms turn about their lower end, the cloth is one flat sheet. Rolling in needs an animation or a switch between `ClothOut` shown and hidden.
* 0074 cannot be folded in. The seams run over the hoops, but the cloth has no wrinkles.
* 0078 always shows 24. Use the blank form with loose numbers for other houses.
* Goods in windows and on shelves are part of the front and always the same. Two shops of the same kind in one street will look alike.
* The collision of the fronts is made of boxes. It does not follow mouldings, brackets or goods.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0061`, `0064`, `0065` (fronts), `0068_PotteryShop_Front` (back of the brick arch), `0069_ToolKiosk_Body` (feet and ends of the metal roof rolls, stove pipe) and `0226_StoneWall_CornerPier`: open ends closed, faces in one plane separated. Sizes of 0064 change by less than 1 mm; origin, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0077_TileBorder_End`, `0227_WindowWall_SlideShutter`, both leaves of `0228_DoorwayWall` and `0230_AngledCorner_Floor`: faces that lay in the same plane and could flicker are now 0.5 to 2 mm apart. `0232_RidgeJoint_2m` and `0232_RidgeJoint_End`: on the two ridge boards, the grain of the wood now runs along the board, before it ran across it. Origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: three shelves of `0062_ProvisionsStore_Front` (14 and 24 mm) and the wall plate of `0239_LeanToStore_2m`; its lead flashing follows the wall down to the roof. Origin, module size, connection points, collision and material names are unchanged.
