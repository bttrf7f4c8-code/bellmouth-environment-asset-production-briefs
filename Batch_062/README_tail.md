## Materials to set up by hand
* **Glass** slots (`M_BM_AmberGlass`, `M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** in bowls, tubs and puddles uses `M_BM_WaterFilm` or the project's own still-water material. The puddles are flat sheets 1 to 2 mm above the ground: on a sloping street sink or remove them, or use a decal.
* **Ice** uses one opaque material with a light, rough surface. A subsurface material looks better if you have one.
* **Nets, gauze and wire mesh** (`2862`, `2871`, `2872`, `2875`, `2879`) are real threads and wires, no cut-out texture. They cost triangles and can shimmer from far away: use a lower detail level, or replace them there by a masked plane.
* **Leaves** use the two-sided foliage atlas; the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* Slots ending in `_White`, `_Dark`, `_Buff`, `_Sage`, `_Rose`, `_Tarred` and similar are tints of one texture set each; a material instance with another colour is enough.

## Putting a market together
* Do not mix the three groups on one square at the same moment. V4 and V6 go together on a wet morning, V5 stands alone at closing time.
* The rows are made as a before and after: exchange `1868` for `2368`, `1874` for `2374` and so on at the same place when the day in the game moves on. The pieces have different footprints, see the table below.
* The stalls themselves come from Batch_013 and Batch_038; the counter pieces of this batch are made for a table height of 0.75 to 0.90 m.
* Goods are part of the mesh of their basket or tray. Single fruits cannot be picked up.
* Slates, signs and coins show pictures and strokes only, no letters or figures of a real script. The coins show a plain ring. The fish are of no real species. If the project has its own money or signs, tell us and they change.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small and hanging pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, paving and tables are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 44 files carry a notice (texture finer or coarser than the nominal tile on a small part (43), uv area (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Lids, doors, scales, bells, blinds and curtains are posed and part of one mesh. Cloth is a thin closed sheet that hangs still.
* **The full pieces are heavy for props of their size,** because every fruit, fish and coin is a body of its own. The five heaviest, in triangles: `2862` 83,480, `1872` 64,348, `1867` 63,576, `2379` 59,262, `1862` 59,134. Without Nanite they need made or automatic detail levels before a whole market is filled with them.
* **Repeats are noticed.** The same bitten slice or rolled sack twice in one view gives the copy away: use each V5 piece once per square.
* **Leaves of cabbages, salads and herbs are flat cards.** They look right from standing height, not from a hand's width.
* **`1879` is empty under its cloth.** The bulges are closed shapes; do not open the stall.
* **The canopies `1880`, `2380` and `2880` have only been set on the numbers of `ORRA-0401`,** not tried on the cart in Unreal.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2868_StaddleDeck_BoardRoof`: the necks of the tied sacks are closed. Origin, size, connection points, collision and material names are unchanged.
