## Materials to set up by hand
* `M_BM_RibbedGlass` is new: see section 2. `M_BM_PaneGlass` and `M_BM_WindowGlass` are the see-through panes of the earlier batches.
* `M_BM_LampGlow`: emissive, warm (about 2700 K).
* `M_BM_WaterSurface` and `M_BM_WaterfallSheet`: the water shader of the earlier water batches. The manifest names the textures and what the vertex colours mean. In the stream the water flows towards -X of each piece (vertex colour B = speed).
* `M_BM_FigLeaf` and all `M_BM_FoliageAtlas...` slots: shading model Two Sided Foliage. For `_NeedleGreyGreen`, `_PetalPaleBlue` and `_PetalWhite` use the base colour as subsurface colour: with a yellow one the blue flowers turn cream in the low sun.
* New tints, that is the plain material times a colour: `M_BM_BarkFig_FigSkin`, `_OldBrown`, `M_BM_FoliageAtlas_CitrusSkin`, `_LeafFresh`, `_NeedleGreyGreen`, `_PetalPaleBlue`, `_PetalWhite`, `M_BM_PaintedTimber_GateBlueGreen`, `M_BM_TimberWeathered_TableSilver`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## 5. The layout
`validation/scenes/garden/` holds the garden of the concept picture as a layout file with the positions of all 258 pieces (5,765,015 triangles); `previews/_assembly_garden_*.png` are its pictures. It replaces the garden of Batch_082. What still differs from the concept picture:

* The light in the concept picture is warmer: golden patches of sun through the leaves on the path, sun rays beside the gate. Here the path lies in flatter, greyer light.
* The paving in front of the house is wider and emptier; in the concept picture beds and climbers come closer to the path, and more of the bay can be seen.
* The fig leaves are darker and hang as a closer mass.
* The two people and the smoke over the roof are not part of the library.
* The house stands a little farther away and shows fewer chimneys; the lavender grows in larger mounds.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_garden_*.png` are Blender renders with stand-in water, haze and open ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 43 files, 26 without a remark, 17 with a notice, no failure. The notices: the origin of 14 pieces lies outside the body on purpose (up to 2.6 m: garden room, stream, soil and court filler are placed by the point of the path or loggia they belong to); on the shrub and the citrus tree 1 to 3 % of the leaf corners are shaded away from their face, so that the crown looks round; the rope of the wash line has 3.4 times finer texture than usual.
* **Direction of the faces:** 43 of 43 as meant.
* **Faces in the same plane:** none in the 43 files.
* **Looking in from outside:** 39 of 43 closed. The fig (5.4 % of the view rays) has single, two-sided leaves. On three stream beds (0.3 to 0.7 %) the outer edge of the earth bed is open towards the ground beside it: let the terrain cover it.
* **Wrong corners in flat faces:** none in the 49 faces that the tool could judge.
* **Grain across the wood:** the tool judged only 3 long boards in this batch; none has the grain across.
* **The layout:** 258 pieces with 324 collision bodies: no two pieces stand in each other except the 40 pairs where it is meant (the list `MEANT` in `scenes.py` names them). `tools/placement/ground_check.py` compared 150 plants and stones with the ground: none hangs free or is buried.

## Known weak points

* **The picture is still not the concept picture.** Section 5 says where it differs.
* The house is a closed shell. Its two back sides carry the stone as a texture, not as blocks.
* The garden room behind the glass is empty but for its lamps and window; it is made to be seen through the panes.
* Nobody has walked through the layout, and nobody has measured what it costs in the game. The fig (102,480 triangles), the climber and the rosemary have no lighter levels yet.
* The clock dial has twelve strokes; that Orra divides its day into twelve hours is an assumption.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.
