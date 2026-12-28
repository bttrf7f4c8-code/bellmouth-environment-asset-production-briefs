## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water, rock ledges,
walls, rails and paving are stand-ins, and some of the plants between them are from Batch_007 and Batch_031.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 60 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest: 60 files, no failure; 16 files carry a notice (texture finer or coarser than the nominal tile on a small part (9), normals (3), pivot outside the body, on purpose (3), uv area (1), degenerate triangles (1)) (`validation/`).
* **Faces:** stems, stones and cushions were checked for surfaces that are turned inside out: 60 of 60. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.
* **Heaviest piece:** `2195_ThornWedge_2m` with 54,003 triangles.

## Decisions for the project
* **Plants that look like earth plants.** Ivy, thorn, heather-like shrubs and climbing vine are kept recognisable because the concept pictures show such climbers. If Orra's plants should look stranger, the atlas cells can change without touching a mesh.
* **Seasons.** On a planet with a fixed sun there are no seasons from the sun's height. The dormant forms are explained by dry spells and by leaf ageing. If the story needs true seasons, that is a decision for the project, not for this set.
* **`2696` dead ivy and `2697` pruned vine** suggest people who look after walls and rails. Use them where somebody lives.

## Known weak points
* **No plant has been seen in Unreal.** Loose leaves under Nanite are the largest cost risk: test ten of `1695` or `2700` side by side before filling a map.
* **Flowers and berries are simple.** They hold from about half a metre, not for a macro shot.
* **`1689`, `1690`, `2189`, `2689`, `2690` and `1700` are skins** that need rock or ground behind them. From below they are open.
* **`1698` fits a flat gutter floor about 0.46 m wide.** In a round channel its sides stand free.
* **`1682` does not react to water.** Its floating leaves are fixed at 3 to 6 mm above z = 0; on waves they will dip under.
* **The barks have no height map.** Close-ups rely on the normal map.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1694_VioletCarpet_MossyRoot` and `2188_CrescentMat_LeeFlowers`: the open root ends are closed. Origin, size, connection points, collision and material names are unchanged.
