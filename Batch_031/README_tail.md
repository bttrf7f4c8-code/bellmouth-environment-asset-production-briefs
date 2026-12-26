## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water,
walls, rails and paving are stand-ins, and some of the plants between them are from Batch_007.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest (`validation/`).
* **Faces:** stems, stones and cushions were checked for surfaces that are turned inside out. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.

## Decisions for the project
* **Wisteria and thorn hips** (`1197`, `1195`) are recognisable earth plants because the concept pictures show climbers of that kind. If Orra's plants should look stranger, the atlas cells can change without touching a mesh.
* **`1200`** is made for a wet year. For a dry season use the grass sets of Batch_007 alone.

## Known weak points
* **No plant has been seen in Unreal.** Loose leaves under Nanite are the largest cost risk: test ten of `1200` side by side before filling a map.
* **Flowers are simple.** Petals are single sheets with few corners; they hold from about half a metre, not for a macro shot.
* **Lichen on `0690` and `1190`** is a thin raised shell. It fits its own stone only; no lichen texture for other stones exists yet.
* **`0690`** is a stone of its own that sticks 2 cm out of the wall. It looks right in rubble walls and wrong in smooth ashlar.
* **The barks have no height map.** Close-ups rely on the normal map.
* **`0689` and `0681`** do not know your paving. They must be shifted by hand until they sit on real joints.
