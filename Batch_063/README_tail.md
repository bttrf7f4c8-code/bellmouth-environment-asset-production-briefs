## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water and brine** (`1889`, `2385` and `2387`) use `M_BM_WaterFilm` or the project's own still-water material.
* **Light:** the lantern in the barrel cupboard `1886` has a small glowing flame (`M_BM_LampGlow`, emissive); give it a dark material if the store should be unlit. The candles of `2390` are not lit.
* Slots ending in `_Replaced`, `_Silver`, `_Tarred`, `_Buff`, `_Sage`, `_Rose` and similar are tints of one texture set each; a material instance with another colour is enough.
* `M_BM_SandDry` is new in this batch: dry coarse sand, one tile covers 1 m, usable for other boxes and floors too.

## Using them
* **Before and after:** exchange `1881` for `2381`, `1886` for `2386`, `1898` for `2398` and so on when time passes in the game. The outlines differ; see the size column.
* **A harbour corner** needs only a few of them: one V4 piece that invites a look, two or three V5 or V6 pieces beside closed crates of Batches 014 and 039.
* **Room for more:** the crate `2883` is hollow and empty, the bin `2400` holds only a few parts. Goods of other batches can be put into both.
* **Marks on crates** are our own: ring over two waves, two arrows for upright, a drop under a roof for keep dry. Labels and tags are blank or carry strokes only. No real script, no real shipping sign.
* `2396` is a case with dressings: clean goods only, no blood, no cross or other real medical sign.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, paving and tables are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 46 files carry a notice (texture finer or coarser than the nominal tile on a small part (45), degenerate triangles (2), normals (1)). Results per piece are in `validation/`.
* **Direction of the faces:** all 60 meshes face outward (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Lids, doors, wheels, taps and folding trays are posed and part of one mesh. The wheels of `2886` and `2900` are round and on real axles, but they must be split off before they can turn.
* **Goods cannot be picked up one by one.** They are part of the mesh of their container.
* **Triangles:** `2382` has 66,580, `2386` 54,346, `1890` 52,590 and `2390` 51,296; all others are below 41,000. The heavy ones are meant for Nanite.
* **Collision is simple.** Boxes and round hulls follow the container, not the loose tools, boards and straw beside it; those can be walked through.
* **Repeats are noticed.** The same tipped jar or torn board twice in one view gives the copy away: use each V5 piece once per place, or turn it.
* **Straw is a closed, bumpy sheet with single stalks on it.** Good from standing height, simple from a hand's width.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1885_CutawayCask_StavesShown`, `1886_DoorBarrel_HarborStore`, `2386_BiscuitBarrel_HalfEaten`, `2885_SledgeCask_RopeHoops` and `2886_TruckBarrel_TinPatches`: a thin loose tongue inside the staves closes the joints of 2 mm, so no light comes through. Origin, size, connection points, collision and material names are unchanged.
* `2383_LunchCrate_Upturned`: the neck of the tied sack is closed. Origin, size, connection points, collision and material names are unchanged.
