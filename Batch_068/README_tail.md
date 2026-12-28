## Materials to set up by hand
* **Dragonfly wings** (`M_BM_DragonflyWing`) of `1927` and `2927` are partly transparent: Masked with dithering or Translucent, two-sided. Nanite does not take translucent slots. The dark wings of `2427` are opaque and need nothing special.
* **Leaves, grass and reed** are two-sided foliage without an opacity mask (real shapes, the atlas has no alpha channel), the same atlas as in the flora batches.
* **Fur and feather spikes** use the skin material of the animal itself: opaque, one-sided, no masked cards.
* **Water is not part of any piece.** Place your own surface at the height that the table names. Wet fur, mud and stone are in the vertex colour (R).

## What goes together
| Place | Pieces |
|---|---|
| Marsh and pool | `1921` to `1923`, `2421` to `2423`, `2922`, `2923`, `2436`, floating nest `2439`, `2425`, `1927` |
| Stream | `2424`, `2427`, `2432`, `2438`, `2440` |
| Tide line | `1928`, `2928`, `2431`, `2437`, `1938`, `2938`, `2433`, `2434` |
| Under water | `2428`, `1929`, `2429`, `2929`, the schools, `1937`, `2937` |
| Hedge, garden and wall | `1924`, `2924`, `1925`, `2925`, `1926`, `2926`, `2927`, `1931`, `2931`, `1932`, `2932`, `1939`, `2939` |
| Pasture | `1935`, `2435`, `2935`, `1936`, `2936` |
| Edge of the wood | `1933`, `2933`, `1934`, `2934`, `1940`, `2940` |

* **The wind:** the V4 pieces turn their back to it or hide from it. Turn `1936` so that its tail points against the wind of the map, and the open side of `1921`, `1928`, `1939` and `1940` away from it.
* **With and without base:** companions called `_Alone`, `_NoLeaf`, `_NoReed`, `_NoBark`, `_NoMud` or `_NoStone` are the same animal without its stone, leaf or ground, for your own scenery.
* **`2435`** needs steps of 0.30 and 0.37 m when you use it without its ledge.
* **`2934`** (the stretching fox) and `1934` (asleep) are one animal: use one or the other, not both side by side.
* **Burrows** have their holes above the ground. The landscape needs no hole.

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. Small animals are shown large: read the size in the asset table, not in the picture. Ground, water and walls in the `_assembly_*.png` pictures are stand-ins and not part of the delivery; plants and boulders in them come from other batches.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 78 files, no failure; 37 files carry a notice (texture finer or coarser than the nominal tile on a small part (35), normals (1), degenerate triangles (2)). Results per piece are in `validation/`.
* **Direction of the faces:** 78 of 78 meshes face outwards (`validation/orientation_report.json`).
* **Fur:** every lock has normals of its own, turned towards the viewer. Import the normals; do not recalculate them, or the coats look like small hard spikes.

## Known weak points
* Nothing here has been seen in Unreal.
* **No animal is rigged or animated.** An animal that stands perfectly still is noticed after a few seconds. The sleeping, lying and hiding ones hide it best; the striking bird, the stretching fox, the scratching duck and the swimming animals need a rig or a very short moment.
* **The poses are not neutral.** They cannot share the skeleton pose of Batch_017 without posing work.
* **The heaviest pieces:** `1936_PackAnimal_TailToTheWind` 116,098, `2435_Goat_ForefeetOnLedge` 109,560, `2436_PackAnimal_WadingToDrink` 109,426, `2936_PackAnimal_AsleepHeadBack` 103,990, `1925_Moth_InACrackOfBark` 102,968, `2430_SilverRibbon_AlongTheShore` 102,960, `2435_Goat_ForefeetUp_Alone` 101,598, `2935_Goat_GrazingOnKnees` 100,158. They are meant for Nanite; without it they need LODs first.
* **Collision is simple:** boxes for the animals, a few hulls for stones and banks. Insects, shells and fish do not need any; switch it off for them. Nobody can crawl into a hole.
* **Fins, wings, leaves and hair are stiff.**

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1928`, `2428` and `2928` (crabs): the eyes now stand on stalks that grow out of the shell and sit in a cup. `1927`, `2427` and `2927` (dragonflies): the eyes are closed at the back and sit on the head; before, they were open half shells that stood off it. Origin, size, connection points, collision and material names are unchanged.
