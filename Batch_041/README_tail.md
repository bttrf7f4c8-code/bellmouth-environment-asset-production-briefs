## What goes together
| Place | Pieces |
|---|---|
| Meridian line in the hills | `1443`, `0943`, `1444`, `0944`, `1449`, `0949`, `1452`, `0952`, `1453`, `0953` |
| Old farm in the fields | `1445`, `0945`, `1446` and its parts, `0946` and its parts, `1460`, `0960` |
| Old gate or memorial place | `1447`, `0947`, `1458`, `0958`, `1451`, `0951`, `1441`, `0941` |
| Old railway | `1454`, `0954`, `ORRA-0954_SignalPost_Lattice`, `1450` |
| Archive or cave | `1455`, `0955`, `1456`, `0956`, `1442`, `0942`, `1457`, `0957` |
| Research site | `1459`, `0959`, `1448`, `0948`, `1452` |

* **Signal post `ORRA-0954_SignalPost_Lattice`** stands alone and also fits the long signal box, which has no post of its own.
* **Rubble kit:** lay `ORRA-0946_RubbleKit_SmallHeap` against wall ends and hide its rim with the scatter piece of Batch_017.

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. Ground, banks and sea in the `_assembly_*.png` pictures are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 44 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walk test:** a player-sized body was walked through the nine pieces listed in `walk_floors.json` (`validation/walk_report.json`).

## Decisions for the project
* **The row of light and dark discs** on the long mosaic `1442` can be read as the phases of a moon. The set does not claim that Orra has one. If it has none, use `0942` or cover that part.
* **The bare signs** on `0941`, `0956`, `1441` and `1456` are decoration without meaning. They stand for no group of the story and copy no real script.

## Known weak points
* Nothing here has been seen in Unreal.
* **The large ruins are heavy** (19 of the 44 meshes are above 100,000 triangles; `1459` has 675,236, `1454` 644,406, `1445` 492,538) because every stone is a separate body. They are meant for Nanite. Without Nanite they need LODs first.
* **Collision follows walls, steps and floors.** Loose stones, ivy, fallen sheets, cords and glass have none.
* **Rubble, ivy and weeds are part of the meshes.** When you place the same ruin twice, turn it and cover one side.
* **The earth of `0960`, `1457` and `1460` is a mesh with one earth material.** Its rim will show until it is blended into the landscape.
* **Nothing can be opened, turned or broken.** The doors, the grilles and the instrument are scenery.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0945_HouseShell_Gable`: on the shelf over the fireplace, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `0958_MemorialStair_Foot` and `1458_MemorialStair_Wide`: coping stones, stone balls and the fire bowl now rest on the walls; before, there was an open joint of 1 to 3 cm under the stones. In `1458` the lowest coping stone lies level instead of bridging the bend. The outer size changes by 2 cm in height. Origin, collision and material names are unchanged.
