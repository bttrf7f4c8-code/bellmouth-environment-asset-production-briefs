## Pictures
`previews/<name>.png` shows each piece with its water, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The plain ground round a piece is a stand-in.
The `_assembly_*.png` pictures place the finished meshes together with pieces of Batches 003, 007 and 046; hills, flat ground and far water are stand-ins.

## Water in Unreal
The water materials are described in `WATER_IN_UNREAL.md`. Short version: Single Layer Water for `M_BM_WaterSurface`, translucent for `M_BM_WaterfallSheet`, `M_BM_FoamEdge` and `M_BM_PuddleFilm`; pan the maps along U; use G for foam, R for colour and opacity.
Splash and mist are not meshes: add Niagara at the feet of `1652`, `1653`, `1658`, `1660`, `2658` and `2660`.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 119 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`): 119 files, no failure; 73 files carry a notice (pivot outside the body, on purpose (52), uv layer (44), seam x (6), degenerate triangles (3), texture finer or coarser than the nominal tile on a small part (3), seam y (1))
* **Faces:** all 119 meshes face outwards; no surface is turned inside out.
* **Joints:** `joints.json` lists every joint that was measured against Batch_003, `validation/joints.txt` the results.
* **Walking:** 20 of 20 tested pieces (paths, fords, steps, quay and canal edges) can be reached and crossed. The check knows no slope limit and does not know wading. This is a geometry test in Blender, not a run in Unreal.

## Known weak points
* **Nothing has been seen in Unreal.** The look of the water in the pictures is a Blender material.
* **Heavy pieces:** the heaviest are `2645_CisternGreen_Basin` with 180,645, `1656_GravelHigh_ScouredLag` with 168,762 and `1645_CisternHigh_Basin` with 166,296 triangles. They are meant for Nanite; without it they need LODs.
* **The surface does not move by itself.** Rings round stones, standing rollers, jets and swell are frozen shapes; the material and the actor have to move.
* **States do not blend.** A piece shows one state; there is no morph from high to low water. Swap the pieces while nobody looks, or keep one state per place.
* **Collision of beds is simplified:** flat steps and boxes instead of every stone. Reeds, grass, weed, ferns, roots, small stones and water have none.
* **Back sides:** falls, springs and canal walls are open behind and go into the ground.
* **Gate, float, chains and flood boards** are part of their meshes and do not move; only the gate leaf of `2159` is a loose piece.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2642_BendGreen_UndercutRoots`, `2649_SandGreen_DuneEdge` and `2656_GravelGreen_WillowherbBar`: the fine roots at the washed edge now begin in the earth or on a thicker root; before, many began several centimetres in the air. In `2642` the shoots grow out of the stool and the sawn stems are closed with end grain; its highest shoot is 7 cm lower. Origin, footprint, connection points, collision and material names are unchanged.
