## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Pieces that lie below the ground stand on a lowered floor in the picture.
The `_assembly_*.png` pictures place the finished meshes together with modules of Batch_002 and plants of other batches; water and flat ground are stand-ins.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 69 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`): 69 files, no failure; 7 files carry a notice (seam x (5), degenerate triangles (2), seam y (2), duplicate faces (1))
* **Faces:** 69 of 69 meshes have no surface that is turned inside out.
* **Joints:** `joints.json` lists every joint that was measured, `validation/joints.txt` the results.
* **Walking:** 15 of 15 pieces meant for walking have no unreachable floor (body 0.36 m radius, 1.92 m tall), against the collision hulls and against the visible surface. The space under the fallen slab of `2629` was tested with a crouching body of 1.4 m; a standing figure does not fit there. The check knows no slope limit; try the steep pieces (`1625`, `2125`, `2638`) in Unreal. This is no engine test.

## Known weak points
* **Nothing has been seen in Unreal.** The large pieces have up to 325,877 triangles and are meant for Nanite; without Nanite they need LODs.
* **Backs are open.** Cliffs, banks and terraces have no rear face; they must be pushed into the landscape or against each other.
* **Ends:** each module end is closed with a plain face, flush with the end or up to about 1.5 cm behind it. It is there so that nobody looks into a hollow shell, not to be looked at. Land sides that go into the ground stay open.
* **Backdrops** use the coarse rock of the older coast silhouettes. From close by it looks like bark, not like rock.
* **Collision on open ground, in caves and under ledges** is fitted to the visible surface (`ground_hulls.py`): the plan is cut into up to 60 sloping rectangles per piece, cave roofs into up to 44 more. Measured on the finished files, the middle of the difference lies between -1.2 and +1.4 cm for every piece; on open ground 90 % of the points lie within about 13 cm (gravel chute `2125`: 19 cm). At the edges of caves and ledges it is more. Single pebbles and stones under about 0.15 m have none. Hollows lower than 1.2 m are closed, because nobody can stand there.
* **Thin parts have no collision:** roots (`1634`, `2134`, `2634`), weed (`1637`), hanging moss (`1621`).
* **Leaning and fallen pieces are static.** The pillar of `2621` and the slab of `2629` do not fall.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2129_ArchShelter_RockBench` and `2629_HalfDownShelter_RoofSlab`: open edges between the rock skins closed. Origin, size, connection points, collision and material names are unchanged.
