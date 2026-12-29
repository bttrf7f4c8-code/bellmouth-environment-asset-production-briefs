## Materials to set up by hand
* `M_BM_PaneGlass` (greenhouse, lean-to frame, glass bells): no texture, needs a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** slots: `M_BM_WaterFilm` has no texture. Use the water material of the project.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; the ground, paths, plain walls and water outside the channel are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 52 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, with the collision hulls and with the visible mesh: the herb circle `1202`, the bean tunnel `1208`, the wagon gateway `1215`, both
  glass hall bays `1216` and the cart barn `1218` pass, 6 of 6. This is a geometric check in Blender, not a walk in Unreal.

## Decisions for the project
* **Crops:** the set shows chard, cabbage, lettuce, leek, carrot, beet, beans, berries, apples, pears and grain, because the brief and the pictures show such plants. No new kinds were invented.
* **What pulls the carts and which animals live on the farm** is not in the brief. `1213` only assumes something larger than a sheep.
* **Hay lofts and ricks** assume winter or dry stores. If Orra has no seasons, treat them as stores against long rain.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Gates and doors are separate meshes and can be turned; the sluice, pump and hand wheel are part of their mesh. No growth stages, no harvest logic.
* **Contents are part of the mesh:** crates, trug, cupboard and stand always hold the same goods.
* **Water is flat.** Jets, overflow and the step at the sluice are simple surfaces without foam or movement.
* **Plants have no collision,** except where the frame blocks the way. A character walks through grain and chard without moving them.
* **Fields repeat.** Turn or mix pieces; `1204` shows its three stooks at the same place in every piece.
* **Greenhouse:** ridge vents and roof vents are fixed. The glass has no thickness effect and no condensation. The path and the beds are part of each bay, so the house needs a level site.
* **Triangle counts** above 90,000: see the table below. They count on Nanite; pieces with glass need the split described above, plants may be cheaper as normal meshes with LODs.
* Thin parts (strings, wires, glazing bars, grain stems) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0718_ToolCupboard_TwoDoors`: loose tongues close the open joints in the back and the sides. Origin, size, connection points, collision and material names are unchanged.
* `0716_LeanToFrame_WallGlass`: the bottom rail of the front was there twice in one place and is now single. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: weed and hoops in `0716_LeanToFrame_WallGlass`, `1216_GlassHall_Gable` and `1216_GlassHall_Staging` (11 to 22 mm), the cord of `0718_ToolCupboard_TwoDoors`, hay, boards and irons of `1218_CartBarn_HayLoft` (11 to 37 mm) and the loose straw of `1220_HayRick_StaddleStones`, which lies on the rick again. The glazing bars in the lantern of `1216_GlassHall_Gable` reach the beam above them (they ended 15 mm below it). The low stone wall of `1216_GlassHall_Gable` has a core now; one could look through its joints. Origin, module size, connection points, collision and material names are unchanged.
