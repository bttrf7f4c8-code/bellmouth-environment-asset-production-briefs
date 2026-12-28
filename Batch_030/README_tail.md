## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water,
walls and paving are stand-ins, and the grass and ferns between the trees are from Batch_007.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest (`validation/`).
* **Faces:** trunks, stakes and stones were checked for surfaces that are turned inside out. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.

## Decisions for the project
* **Fruit** on `0666`, `0675`, `1166` and `1175` is a neutral red and yellow fruit. If Orra has a named fruit, only the atlas cell changes.
* **`1168`** is called a meeting tree because of its shape. It has no story meaning until the project gives it one.

## Known weak points
* **No plant has been seen in Unreal.** Thousands of loose leaves under Nanite are the largest cost risk: test one `1162`, then a group of ten young trees, before filling a map.
* **Heavy trees:** `1162` has about 203,000 triangles, `1168` 149,000, `1174` 139,000, `1170` 136,000, `1161` 123,000. They are single landmarks, not forest trees.
* **Leaves are a little larger than in nature**, so fewer are needed. Next to the lowest branches this shows.
* **The barks have no height map.** Close-ups rely on the normal map.
* **Climbing:** the player can stand on the trunks of `1161` and `1176` because of their collision hulls. Whether that is wanted is a decision for the map.
* **`1178` and `1169`** have openings that look as if one could crawl in; the hulls close them.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1178_HollowStump_Ferns`: the roots now begin in the wood of the stump; before, their open ends stood in the hollow. Origin, size, connection points, collision and material names are unchanged.
