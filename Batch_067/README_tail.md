## What goes together
| Place | Pieces |
|---|---|
| Beach below the old town | `1941`, `1946`, `1948`, `1951`, `1957`, `1958`, `1950`, `1947` |
| Headland | `1953`, `1949`, `1952`, `1954`, `1945`, `1959`, `1960` |
| Old farm in the wood | `2445`, `2446`, `2460`, `2457`, `2448` |
| Lost memorial place | `2447`, `2458`, `2451`, `2455`, `2456`, `2441`, `2442` |
| Meridian line in the hills | `2443`, `2444`, `2449`, `2452`, `2453`, `2454` |
| Site under care | `2945`, `2946`, `2960`, `2956`, `2957`, `2942`, `2941`, `2951` |
| Research site in use | `2959`, `2948`, `2949`, `2952`, `2953`, `2954`, `2944`, `2943` |

* **Before and after:** `2447` or `0447` can become `2947`, `0454` can become `2954`, `0457` can become `2957` when time passes in the game. The outlines are not the same; the change needs a cut or a walk away.
* **Repair signs to reuse:** the discs with dots, the red cords and the pale filling are the same in all V6 pieces, so that a player learns to read them.

## Materials to set up by hand
* **Glass** slots (`M_BM_PaneGlass` in `1948`, `2448`, `2459`, `2946`, `2948`, `2949`, `2954` and `2956`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** in the rock pool, in the stone hand, in the basin and in the runnel uses `M_BM_WaterFilm` or the project's own still-water material.
* **Leaves** (`M_BM_FoliageAtlas`, Opaque, two-sided; the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed) use the second UV set for wind, as in Batches 031 and 052.
* Slots ending in `_Renewed`, `_OldRepair`, `_Replaced`, `_Silver`, `_Tarred`, `_DeepGreen` and similar are tints of one texture set each. The exact colours are in the materials table above and, for all batches, in `MATERIAL_TINTS.csv` (`UNREAL_IMPORT.md`, 4d).

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Ground, banks and sea in the `_assembly_*.png` pictures are stand-ins and not part of the delivery; plants and boulders in them come from other batches.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 63 files, no failure; 11 files carry a notice (texture finer or coarser than the nominal tile on a small part (9), degenerate triangles (2)). Results per piece are in `validation/`.
* **Direction of the faces:** all 63 meshes face outward (`validation/orientation_report.json`).
* **Walk test:** in 20 pieces a walking body (radius 0.36 m, height 1.92 m, step 0.45 m) reaches every place it should, both through the visible mesh and through the collision hulls. `1950` was tested on its own: a body 1.1 m high gets in, one 1.4 m high does not. Reports in `validation/walk_report.json`.

## Decision for the project
* **The abstract sign** (two open rings above a level line) now stands on six pieces of three batches. Tell us whether it may stand for the Brotherhood or should be replaced; the blank plaque of Batch_017 is ready for another one.

## Known weak points
* Nothing here has been seen in Unreal.
* **The large ruins are heavy:** `2454 SignalTower_IvyTower` 424k triangles, `2959 ResearchAnnex_BoardedAndBraced` 381k, `2453 ObservatoryDome_TreeThroughRibs` 372k, `2444 ObservationShelter_MossDome` 357k, `2445 HouseShell_TreeInside` 353k. Every stone is a separate body. They are meant for Nanite. Without Nanite they need LODs first.
* **Collision follows walls, steps, posts and floors.** Loose stones, ivy, cords, canvas and glass have none.
* **Plants are part of the meshes.** When you place the same ruin twice, turn it and cover one side.
* **Ground patches, dunes and banks are meshes with one earth or sand material.** Their rim shows until it is blended into the landscape.
* **Nothing can be opened, turned or broken.** Doors, grilles, lids and instruments are scenery.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2958_MemorialStair_TimberOverlay`: the grain of the bearers under the timber steps now runs along them; before, it ran across. Origin, size, connection points, collision and material names are unchanged.
