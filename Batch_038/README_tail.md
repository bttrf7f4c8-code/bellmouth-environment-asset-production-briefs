## Materials to set up by hand
* **Tinted materials without their own textures.** Seven materials use the textures of another one with a colour multiplier. The FBX files name them, the multiplier is not in the file:

| Material | Textures of | Multiplier (linear R, G, B) |
|---|---|---|
| `M_BM_FishSkins_Smoked` | `M_BM_FishSkins` | 1.35, 1.00, 0.52 |
| `M_BM_GrainHeap_Red` | `M_BM_GrainHeap` | 1.05, 0.52, 0.36 |
| `M_BM_GrainHeap_Green` | `M_BM_GrainHeap` | 0.62, 0.92, 0.52 |
| `M_BM_LinenOat_Sage` | `M_BM_LinenOat` | 0.49, 0.60, 0.63 |
| `M_BM_LinenOat_Slate` | `M_BM_LinenOat` | 0.34, 0.47, 0.56 |
| `M_BM_LinenOat_Ochre` | `M_BM_LinenOat` | 0.90, 0.62, 0.30 |
| `M_BM_LeatherTan_Dark` | `M_BM_LeatherTan` | 0.62, 0.52, 0.46 |
* **Lamp bulbs** (`1361`, `1376`, `1377`) use `M_BM_LampGlow`: emissive colour, about 6 to 10. Real light comes from a spot or point light; for `1361` the light points are in the manifest.
* **Glass:** the bell `0875` uses `M_BM_PaneGlass`, the lantern of `1380` `M_BM_LampGlass`: Translucent or Masked, whichever the project uses for windows (`UNREAL_IMPORT.md`, section 4c).
* **Leaves** use `M_BM_FoliageAtlas` (Opaque, two-sided; the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed), the same as in the plant sets.
* **Cloth** has a thickness of 3 to 4 mm and needs no two-sided material.
* **Chalk pictures** are thin raised strokes of `M_BM_PaintBoneWhite` on the slate material `M_BM_StovePolish`: goods and tally strokes, no letters or figures.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show nine market places with the finished
meshes; walls, paving, beams and plain tables are stand-ins and not part of the delivery. The hand truck and the long dray belong to Batch_024.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the market places (two of them also need `Batch_024.blend`, otherwise they are drawn without the cart), `python fit_test.py` the test of the moving
parts, `python Batch_038/loose_parts.py` from the repository root the search for parts that hang free in the air.

## Tests
* **Re-import:** all 47 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Moving parts and vehicles:** `validation/fit_report.json` lists contacts over the whole movement, the seat of `0880` and `1380` on the vehicles of Batch_024 and the clear heights.
* **Loose parts:** gaps between a part and what carries it were measured and closed. Fruit in a heap, coins and rolled goods still lie up to
  12 mm apart in places, hidden inside the heap. Things that stand freely on the ground or a table (the rain tub of `1378`, the umbrella of `0878` in its foot) are not joined to the rest.

## Decisions for the project
* **Coins** show a plain ring, account book and tags are blank, prices are strokes. Replace them if the project has a currency or signs of its own.
* **Food** is ordinary produce without special names. Nothing here says what grows or is eaten in the story beyond the catalog rows.

## Known weak points
* Nothing here has been seen in Unreal.
* **Heavy pieces.** Our aim is 60,000 triangles for a large piece. Nine market pieces lie above it because the goods are modelled: `1361` and `1378` about 98,000, `1372` 86,000, `1364` 77,000, `1362` and `1366` 71,000, `1370` 67,000; `1375` and `1379` are just
  above. Use Nanite, or a reduced LOD for distance. No LODs were made by hand.
* **Goods are part of each mesh** and cannot be picked up one by one. For an empty stall the goods would have to be removed in Blender.
* **`1371` press stack:** the middle of the stack is a plain drum; it would show if the board were lifted.
* **`1379` closed stall:** nothing is modelled inside, and the walls do not open. It is a night state, not a stall that opens.
* **`0879` covered table:** the bulges are cloth only, there is nothing below.
* **Wheels** of `1363`, `1365` and `1374` do not turn.
* **Canopy `1380`:** the feet and clamps touch the side boards of the dray and cut up to a few millimetres into them, as clamps do. With another cart they would have to be moved.
* **Rope and fruit textures** are finer than the usual texel density (up to six times); this costs nothing but can shimmer at a distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0868_GrainBench_Sacks` and `1368_SackStore_Stack`: the necks of the tied sacks are closed. Origin, size, connection points, collision and material names are unchanged.
