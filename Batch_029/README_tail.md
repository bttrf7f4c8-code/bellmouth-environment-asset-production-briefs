## Tests of the finished FBX files

`python fit_test.py` loads the finished files, sets every front together with its parts and with the pilasters 0076, 0576 and 1076, and moves the parts; it needs `bpy`, `Batch_018` and `tools/` beside this folder.
Report: `validation/fit_report.json`. `python Batch_029/loose_parts.py` (run from the folder above) lists parts that touch nothing.

* **Moving parts:** 47 movements, no contact outside the hinges over the ranges in the table.
* **Stays, props, awning arms:** all touch what they hold; the feet of the pavilion stays end 1.6 mm in front of the post. The arms of 1073 do not cut the cloth, open or closed.
* **Pilasters:** 0076, 0576 and 1076 on both ends of all 17 fronts (51 cases): no projecting part is cut.
* **Way in:** a body of 0.68 x 1.92 m gets from the street at z = -0.15 m through the open doors to a floor behind 16 of 17 fronts, against the collision hulls and against the visible faces. 0566 has no door.
  The tool `walk_check.py` adds the pieces with an own floor: 0565, 1065, the winter garden of 1067 and 1069 (`walk_floors.json`).
* **Light:** straight rays through every closed front, 12 mm apart. What is left are the gaps of about 12 mm under the doors and single points at the corners of mouldings. Open on purpose: 0566, 1066 and the
  slatted gate of 1068.
* **Faces turned the wrong way:** none, by the orientation test.
* **Goods in crates:** measured in 1062, 0572 and 1072: nothing reaches through the floor boards or the sides.
* **Loose parts:** what the script still names are goods on shelves and trestles, panes of glass, wall brackets of pieces without a wall (0563), the end post of the counter 1071, and joints of up to 9 mm.
  1066_Front is left out of this test, it has too many separate tiles.
* **Validator warnings:** 86 meshes pass, 57 have warnings, none fails. 46 meshes have their pivot outside their own bounds, because glass and doors share the origin of the front or hang beside their hinge line. 22 meshes have uneven
  texture density: thin ropes and the fish. Neither is a fault.

## Known weak points

* Nothing here has been seen in Unreal.
* There are no rooms behind the fronts. Put a floor at z = 0 and walls behind them before the player can enter. With see-through glass and no room you look into nothing.
* The market fronts are single meshes of up to 54,000 triangles (1065). Fronts stay under 60,000. Seven companions are above 15,000: canopy and produce of 1062, winter garden of 1067, counter and lockers of
  1071, frame and cloth of 1072.
* Goods are part of a mesh and always the same: produce of 1062, bread of 1063, jars in 1064, clothes in 1065, fish in 0566 and 1066. Leave out or mix the companion meshes on long streets. The goods in the show
  windows of 1064 and 1065 belong to the front and cannot be removed.
* 1065: beside the glass case the lobby is 0.98 m wide, and an open door takes part of it. A character capsule wider than 0.70 m will catch there.
* 0561: do not turn the davit against the wall (0 or -180 degrees): the canvas bundle would touch it.
* 0573 and 1073 have two states and no rolling movement. The eight arms of 1073 are posed one by one; for a moving awning they need a rig.
* The cloth of awnings and sails is stiff. There is no wind.
* The flames of 1063_OvenWall are fixed small shapes. Cover them with a fire effect, or leave out the light if the oven is meant to be cold.
* 1062 and 1074: the columns stand 1.6 to 1.7 m in front of the wall on the street. Check carts and gutters.
* 1071 is an indoor piece without feet below z = 0.
* 1070: the hook of the hoist hangs 1.69 m above the street and the end of its rope 1.38 m, both in front of the gate. Hang the block higher, or leave it out, where people walk.
* The room lamp in the picture `_assembly_bakery.png` is not part of the batch.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0579_LiftCase_Case`: the case now rests on its two brackets, and the joints between sides and front frame are closed. Origin, size, connection points, collision and material names are unchanged.
