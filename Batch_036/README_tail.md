## Materials to set up by hand
* **Lamp bulbs** (`0839`, `1339`) use `M_BM_LampGlow`: emissive colour, about 6 to 10. Real light comes from a spot light on the light points in the manifest.
* **Glass doors** of `1322` use the clear pane material: Translucent or Masked, whichever the project uses for windows.
* **Wet hides and water:** the red channel of the vertex colour holds the wetness; the trough and the tubs use the standing-water material of Batch_010.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show eight work places with the
finished meshes; walls, floors, beams, paving, the two hearths under the hood and one plain table are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the work places.

## Tests
* **Re-import:** all 42 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **Machines:** the sewing machine, the pillar drill, the shear and the fan drum are of an own design and carry no maker's mark. They look driven by small electric motors, treadles or belts. If Bellmouth's
  workshops should have no motors, say so; the drums on `1337` and `1340` can then be replaced by a crank or a belt.
* **Animal hides** (`0836`, `1336`) are plain skins without blood or heads. If the project prefers no hides at all, leave these two rows out.
* **The wave mark** on the sewing machine is plain ornament and stands for nobody.

## Known weak points
* Nothing here has been seen in Unreal.
* **Machines do not move.** Wheels, belts, looms, vises and lamps are modelled in one pose; only the kiln car and the kiln door are separate.
* **Tools, pots and cloth are part of each mesh** and cannot be picked up one by one.
* **Cloth does not move.** The hanging sails are stiff meshes.
* **Small hanging pieces have simple collision or none** on purpose; see the asset table.
* **Heavy pieces:** the turning cabinet `1338`, the kiln `1327`, the creel `1335` and the tool store `1322` have many small parts. Use Nanite, or a reduced LOD for distance.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1327_CarKiln_ArchDoor`: the sawn end of the rail is closed over its whole height. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1327_CarKiln_ArchDoor`: 107 places where brick or mortar faces shared a plane are gone (3 small ones on hidden undersides are left), and mortar fills the black gaps between the door arch and the front wall. The outer size changes by up to 2.6 mm. Origin, connection points, collision and material names are unchanged.
* `0821`, `0822`, `0823`, `1321`, `1322`, `1323` and `1338`: on the drawer bottoms and, in `1338`, the upright partitions, the grain of the wood now runs along the board, before it ran across it. Origin, connection points, collision and material names are unchanged.
