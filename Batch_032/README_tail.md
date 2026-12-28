## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Pieces that lie below the ground stand on a lowered floor in the picture.
The `_assembly_*.png` pictures place the finished meshes together with modules of Batch_002 and plants of Batch_007; water and flat ground are stand-ins.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Faces:** every surface was checked for parts that are turned inside out.
* **Walking:** a player-sized body (0.36 m radius, 1.92 m tall, 0.45 m step) was sent through 12 pieces, once against the collision hulls and once against the visible surface: 0622, 0628, 0630, 0634, 0637, 1122, 1123, 1125, 1128, 1130, 1132 and 1134. It reached every tread, ledge and path; it gets into the one-person cave cell (0628), through the split in the boulder (1123) and in at one cave mouth and out at the other (1128). The report is `validation/walk_report.json`. The check knows no slope limit, so walk the scree path (1125) and the 29 degree river path (1134) in Unreal. This is no engine test.

## Known weak points
* **Nothing has been seen in Unreal.** The large pieces have 100,000 to 210,000 triangles and are meant for Nanite; without Nanite they need LODs.
* **Backs are open.** Cliffs, banks and terraces have no rear face; they must be pushed into the landscape or against each other.
* **Ends:** each module end is closed with a plain face, flush with the end or up to about 1.5 cm behind it. It is there so that nobody looks into a hollow shell, not to be looked at. Land sides that go into the ground stay open. Hide free ends with rocks or `0639` and `1139`.
* **`1135`** repeats visibly if more than about three tiles lie side by side in one row. Turn nothing: the channel only continues along Y.
* **`1138`** has a chute that looks climbable; the collision closes it.
* **`1140`** is a silhouette. Its slopes are coarse and show stretched texture from nearer than about 600 m.
* **Collision on stones and shingle** is flat on purpose, so feet sink up to about 8 cm into the largest pebbles of `1133` and `0633`.
* **Fill behind the gully:** where 1138 meets the older 0138, small slits of light can show between the two backs. Bring the landscape up behind the walls.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1128`: stones and ends that lay twice in one plane are separated, also where two modules stand in a row, and folds in the stone faces are removed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Collision of `0625`, `0632`, `1124`, `1125`, `1126`, `1131`, `1133`, `1137` and `1139`: the hulls are now fitted to the finished surface (6 to 48 convex hulls per piece). Where a person can stand, 82 to 100 % of the area now holds the feet within 10 cm of what you see; before it was 41 to 78 %. The walk check was run again for `1125`. The visible meshes are unchanged, except that `1125_ScreeApron_8m_Path` has two closed cut ends.
* `1121_LongCliff_16m_Buttress`, `1123_SplitGiant_WalkThrough` and `1129_LongShelter_NaturalPier` keep their old, coarser collision: hulls that fit the top better would have closed the split in `1123` and parts of the walking area at the foot of the two cliffs. `1138_GullyHead_WithChute` keeps its collision too, because it closes the chute on purpose.
* `0627_DripLedge_OverPath`, `0628_CaveCell_LowCliff`, `1121_LongCliff_16m_Buttress`, `1127_LongLedge_9m_Gallery`, `1128_TwinCave_OneHall` and `1129_LongShelter_NaturalPier`: the surface of the rock no longer folds through itself at the undersides, the back and the module ends, so there are no holes to look through from inside; the shape changes by less than you can see from the path. The cleft in `1121` now ends inside the rock; before, it opened the back. The outer size changes by up to 8 mm. Origin, connection points, collision and material names are unchanged.
