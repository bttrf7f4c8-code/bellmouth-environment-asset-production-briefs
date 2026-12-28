## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Flames** are emissive (`M_BM_LampGlow`); the points `light ...` in the manifest (`snap.connections`) mark where a warm point light belongs.
* **Map** (`M_BM_MapSheet`), **flag** (`M_BM_CivicFlag`) and the **empty writing fields** are their own material slots: replace the texture without touching the mesh.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed).

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures put finished meshes into a stand-in place;
paving, walls and ground there are not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 87 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind, and for overlapping faces in one plane, which would flicker (`tools/coplanar_check`).
* **Walking test** with a body of 0.36 m radius and 1.92 m height: the gantry `1481` (free width 5 m) and the school arch `1492` can be walked through, both with the collision hulls and with the visible mesh.

## Decisions for the project
* **The emblem** (low sun over two waves in a ring) is the neutral civic mark of the earlier batches. It stands for the town only; it claims nothing about any group of the story. If the town already has a mark, change `civic()` in `orra_signs.py`.
* **The maps and the plan** are inventions without any real place in Bellmouth. Numbers (berth 7, quarter 12, plot 14) are examples.
* **The rings on the Meridian pylon** are an ornament. They must not be read as a hint about the research.
* **Opening hours** are shown as counting strokes, because the calendar and the hours of a place without day and night are a story decision.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Flags, pennants, basket and chain do not move by themselves.
* **Letters are part of the mesh.** To change a word, change the call in `sign_small.py` or `sign_large.py` and build again, or write on the blank sister.
* **Thin parts** (stay wires, halyards, lattice, chains) may shimmer in the distance and have no collision.
* **Large signs need a footing in the level:** the gantry, the masts and the pylon stand on flat ground; on a slope sink the foot or build a level pad.
* **Triangle counts** are in the table below. The heaviest pieces are the trail beacon (stones), the gantry, the market mast and the ferry board.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0994_CraftsSeal_DoorRing` and `1494_CraftsTympanum_CogRing`: on the head of the mallet, the grain of the wood now runs along the board, before it ran across it. Origin, connection points, collision and material names are unchanged.
