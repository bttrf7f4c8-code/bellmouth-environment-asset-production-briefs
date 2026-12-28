## Tests of the finished FBX files

`python fit_test.py` loads the finished files, sets every front together with its parts and with its piers or pilasters, and moves the parts; it needs `bpy` and `tools/` beside this folder. Report: `validation/fit_report.json`.
`python Batch_049/loose_parts.py` (run from the folder above) lists parts that touch nothing.

* **Moving parts:** 44 movements over the ranges in the table, in 16 to 24 steps each. Contacts are left only at hinges and rails: the eyes of the flaps 2062, 2069 and 2569 turn on their pins, the rollers of 2066 touch the rail and the closed panes of 1563 their end posts.
* **Piers and pilasters:** `ArcadePier_Respond` on both ends of the eight V4 fronts, `QuayPier_Battered` beside the eight V5 fronts, both `MendedPilaster` pieces on both ends of the eight V6 fronts (32 cases): no projecting part is cut.
* **Hanging parts, goods, cloths:** 25 pairs; all touch what holds them, apart from the loose pieces 1562_GoodsWall (stands 1.08 m behind the front) and 2567_DoorBench (stands 1 cm in front of the wall).
* **Way in:** a body of 0.36 m radius and 1.92 m height reaches the inside of 21 of the 24 fronts with the doors open, tested against the hulls and against the visible surface. Exceptions: 1562 (passage 0.80 m wide; the 10 cm grid of the test does not find the way, the measured free radius is 0.376 m), 1570 (0.64 m is too narrow for this body) and 2066 (only with the storm doors lifted off). That test puts a floor behind each front. In `validation/walk_report.json` the four arcade slices and three fronts are tested alone; for the three fronts the only floor is the sill in the doorway, so there an area of 0.03 m² was accepted instead of the usual 0.6 m².
* **Light:** straight rays through every closed front, 10 x 12 mm apart. What is left are gaps of 8 to 12 mm under the doors and single points at the corners of mouldings. Open on purpose: 1562, 1566, 1568 (window), 1570 (one panel
  is shown open), 2062 (windows), 2066, 2070, 2562 (box under the left window), 2566 and 2570.
* **Faces turned the wrong way:** none in 177 files (`validation/orientation_report.json`).
* **Validator:** 177 files, no failure; 85 files carry a notice (pivot outside the body, on purpose (50), texture finer or coarser than the nominal tile on a small part (40), seam x (2), uv area (2))

## Known weak points

* Nothing here has been seen in Unreal.
* There are no rooms behind the fronts. Put a floor at z = 0 and walls behind them before the player can enter. With see-through glass and no room you look into nothing.
* No mesh is above the triangle budget.
* The arcade slices have a ceiling but no upper floor. Without an upper wall at y = -2.40 m the back of the beams and a flat stone head show from above.
* 1570: with both panels turned the free way is only 0.64 m on either side. Use the left panel for people and both for goods.
* 1574: the scallops of the fan hang down to 1.57 m. Only for bays with a counter or a bench below.
* 2066: the storm doors have no parking place on the bay itself. They pass the end of the bay, where the pier `QuayPier_Battered` would stop them. Beside a pier they can only be lifted off the rail.
* 2070: the outer leaves need 1.60 m of free pavement when the gate is open.
* 2570: the raking shore takes 1.2 m of the pavement.
* Goods are always the same: jars, bread, fish, cloth. Leave out or mix the companion meshes on long streets. The ware in 2068 and the goods in the windows of 1564, 2064, 2065 and 2564 belong to the front and cannot be removed.
* Cloths are stiff. There is no wind.
* Two numbers (52, 9) have a blank version; for 48 there is a blank pair of tiles.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1566_FishArcade_Front`: the brick arch is closed at the back; seen from inside the passage it was open. Origin, size, connection points, collision and material names are unchanged.
