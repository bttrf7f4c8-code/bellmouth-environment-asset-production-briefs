## Materials to set up by hand
* **Cloth:** `M_BM_LinenOat`, `_Sage`, `_Slate` and `_Ochre` are one set of maps with a tint each; the tint is already in the exported textures, so four plain instances work. A cloth shading model is
  optional; the maps are made for the default one.
* **Leaves** (`1317`) use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). Set the wind strength to zero indoors.
* **Reed screen `0813`:** the gaps between the reeds are real gaps, not a mask.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures furnish six rooms with the
finished meshes; walls, floors, the window and the plain bench under the settle cushions are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the room pictures.

## Tests
* **Re-import:** all 46 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **Paintings and rugs** show only landscape, boats, birds, plants, a jug, shells and sails. They were drawn for this set and tell no story. If a picture should show a particular place of Bellmouth, send a
  sketch or a name; only the texture changes.
* **The wave mark** on beds, chests and sacks is plain ornament and stands for nobody.

## Known weak points
* Nothing here has been seen in Unreal.
* **Drawers and most doors do not move.** Open drawers are modelled open. Only the right door of `1306` is separate.
* **Cloth does not move**, and folding pieces (`0808`, `0809`) have no folded pose.
* **Contents are part of the mesh:** books, folded linen, boots, cloaks and hats cannot be taken away one by one.
* **Curtains, strips, rugs and small wall pieces have no collision** on purpose.
* **Heavy pieces:** the bead strips `0815`, the wardrobe `1306`, the library `1312` and the rush seats have many small parts (see the asset table). Use Nanite, or a reduced LOD for distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0801_CaptainBed_ThreeDrawers`, `0807_TallChest_SixDrawers`, `1306_FamilyWardrobe_ThreeBays`, `1307_LowChest_NineDrawers` and `1308_LongSideTable_LowerShelf`: on the drawer bottoms, the grain of the wood now runs along the board, before it ran across it. In `1308` the folded cloths are smaller and no longer stick out through the side of the basket. Origin, size, connection points, collision and material names are unchanged.
* `1306_FamilyWardrobe_ThreeBays`: the sides now reach the closed door; before, there was a gap of 5 mm. Origin, size, connection points, collision and material names are unchanged.
