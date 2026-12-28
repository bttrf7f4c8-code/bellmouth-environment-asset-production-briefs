## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** (`1272`): spouts and bowls are their own slots, without texture. Use the water material of the project.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.
* **Paper** on the notice boards has pen strokes only. Replace the texture for real notices.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes;
the paving and the plain walls are stand-ins and not part of the delivery. Two of them are evening pictures with a dimmed sun, to show the lamps.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 42 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walking test** with a body of 0.36 m radius and 1.92 m height: the vine arbour `1270` and the market tent `1278` can be walked through from all open sides, with the collision hulls and with the visible mesh.

## Decisions for the project
* **Clock faces** have twelve strokes and no figures, and all clocks show the same fixed time. The planet always shows the same side to its sun, so how people there divide the day is a story
  decision. If it is not twelve, change `dial()` in `civ_base.py`.
* **The clock pillar** repeats the horned bell of the harbour picture on purpose. If that tower is meant to be the only one of its kind, leave `1280` out.
* **Signs** show pictures (water, leaf, house, fish, bell, bread) and bars instead of words. No place names were invented.
* **The large wall light** and all other pieces carry no emblem.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Bell, clock hands, folding bench, drying arms and cloth do not move. Only the bell of `1280` is a separate mesh.
* **Contents are part of the mesh:** cups, jug, fruit, washing, herbs and plants cannot be taken away one by one.
* **Cloth and ropes have no collision.** People walk through washing and tent edges; keep the guy ropes of `0778` and `1278` out of the walking line.
* **Tent** `1278` is made for level ground.
* **Triangle counts** are in the table below. The largest pieces are the drying stand, the vine arbour and the washing lines.
* Thin parts (chains, wires, ropes, lantern bars) may shimmer in the distance.
