## Materials to set up by hand
* **Dragonfly wings** (`M_BM_DragonflyWing`) are partly transparent: Masked with dithering or Translucent, two-sided. Nanite does not take translucent slots.
* **Leaves, grass and reed** are two-sided foliage without an opacity mask (real shapes, the atlas has no alpha channel), the same atlas as in the flora batches.
* **Fur and feather spikes** use the skin material of the animal itself: opaque, one-sided, no masked cards.

## What goes together
| Place | Pieces |
|---|---|
| Marsh and river | `0921` to `0923`, `0927`, `0929`, `0930`, `1421` to `1423`, `1427`, `1429`, `1430`, nest `1439` |
| Hedge and orchard | `0924` to `0926`, `0939`, `1424` to `1426` |
| Tide line | `0928`, `0931`, `0937`, `0938` and their large sisters |
| Farms | goats `0935`, `1435`, pack animals `0936`, `1436` with its saddle |
| Hill paths | `0932` to `0934`, `0940`, `1432` to `1434`, `1440` |

* **Drake and duckling:** the drake stands and is for the shore only. The duckling has no visible legs and swims when sunk by 1.8 cm.
* **Songbirds** come with and without their twig. The branch under the feet is 1 cm thick for the fledgling and 1.7 cm for the singing bird.
* **Saddle `ORRA-1436_PackAnimal_Large_Saddle`** is cut to the large animal. The saddle of `0436` does not fit it.
* **Burrows** have their holes above the ground. The landscape needs no hole.

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. Small animals are shown large: read the size in the asset table, not in the picture. Ground, water and walls in the `_assembly_*.png` pictures are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 50 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind. For this batch the check was made finer, so that it also sees animals of a few centimetres.
* **Fur:** every lock has normals of its own, turned towards the viewer (corrected on 27 December: before, the undersides pointed away and beards and manes were black). Import the normals; do not recalculate them.

## Known weak points
* Nothing here has been seen in Unreal.
* **No animal is rigged or animated.** An animal that stands perfectly still is noticed after a few seconds. The sleeping, lying and basking ones hide it best; the stalking bird and the singing bird need a rig or a short moment.
* **The poses are not neutral.** They cannot share the skeleton pose of Batch_017 without posing work.
* **Hatchlings, eggs and nest are one mesh.** The empty nests are separate pieces.
* **Collision is simple:** one box per animal, two or three for the burrows. Nobody can crawl into a hole.
* **Fins, wings and hair are stiff.**

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0928_CoastalCrab_Young` and `1428_CoastalCrab_ClawsUp`: the eyes now stand on stalks that grow out of the shell and sit in a cup; before, the shell had torn faces and small holes in front of them; the textures `T_BM_SkinCrabYoung` and `T_BM_SkinCrabOld` were made again to fit. `0927` and both versions of `1427` (dragonflies): the eyes are closed at the back and sit on the head; before, they were open half shells that stood off it. Origin, size, connection points, collision and material names are unchanged.
