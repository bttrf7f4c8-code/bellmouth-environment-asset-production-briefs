
## Materials to set up by hand
* `M_BM_WaterSurface` and `M_BM_WaterfallSheet` are **water shaders**, as in Batch_033: the vertex colour carries depth (R), foam (G) and speed (B); the manifest names the helper maps. Without movement the falls look like corrugated sheet.
* `M_BM_FoliageAtlas` with its tints and the other leaf materials are **opaque and two-sided**: the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* Materials with a tint in their name use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`. Some layouts tint a material further (`view.tint` in their `layout.json`): use a material instance.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. Water is shown together with the piece it belongs to. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 41 files, 39 without a remark, 2 with a notice, no failure. The notices: the origin of `1260_PumpHall_WeirFullFlow` lies 0.14 m outside its body, on purpose, because it shares the origin of the basin it belongs to; on `1117_PipeBridge_Long_ValveLodge` 16 of 66 400 triangles have almost no area.
* **Direction of the faces:** 41 of 41 as meant.
* **Faces in the same plane:** none.
* **Looking in from outside:** 31 of 41 closed. The eight clay-tile pieces (0.4 to 1.5 % of the view rays) are open at the upper ends of their tiles, where the next course or the ridge covers them. The two walls with remains of plaster (0.7 %) are open along the upper edge of the 12 mm plaster skin, which the next storey covers.
* **Wrong corners in flat faces:** none. **Grain across the wood:** 10 long boards looked at, none across.
* **Overlaps in the layouts (corrected after delivery):** this line used to say that no two pieces stand in each other by accident. **That was wrong.** The check had been told that every overlap was meant. Looked at again on the visible meshes, 33 pairs overlap that should not (engine 1, farm 2, garden 14, gorge 1, harbour 1, kitchen 1, market 4, pumphall 2, street 7), by 3 to 39 cm. Most are garden paving; the ones you would notice are two street houses, boulders in the trestle bridge, a crate in a clay pot and a gull inside a boulder. The list is `validation/layout_overlaps.json`. The meshes are not affected. **Use the layouts of Batch_082 instead; they are corrected.**
* **Corrected after delivery:** in the `farm` layout the two copper wall pipes (`0247_WallPipe`) ran down into the ground; now they go up the wall. The farm pictures still show the old position; Batch_082 has the layout with new pictures.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are still not the concept pictures.** The table in section 7 says where each one differs.
* `1162_FarTrees_...` are for the distance: from close by the leaves are far too large.
* `1117_PipeBridge_Long_ValveLodge` has no inside, its door and shutter do not open.
* **Colours in the pictures:** the sun of the layouts is a strong orange. It turns dark green in direct light into khaki. Some layouts therefore tint the louvred screens and the shop front (`view.tint`). The hull of the trawler also keeps only 22 % of its gloss (`shine`; in Unreal *Specular*): its paint is almost black, and in this sun one would see the gloss only. With the light of the game this may not be needed: judge the plain materials there first.
* The gulls have no skeleton. For flocks that move you need an animated version.
* `0225_BrickWall_CornerQuoins` covers the corner of two brick walls on the outside only.
* Clay tiles, turf and trees are used by the hundred. There are no light versions yet, and nobody has measured what they cost in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository, Batch_079 included (its sky, and its rocks for the pictures of the surf).

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0225_BrickWall_2m`, `0225_BrickWall_PlasterRemains_2m`, `0225_BrickWall_CornerQuoins`, `0227_BrickWindowWall_2m`, `0227_BrickWindowWall_PlasterRemains_2m` and `0228_BrickDoorwayWall_2m`: the top of the wall now ends at 2.993 m like the other walls of the kit; before, it lay exactly in the plane of the floor boards at 3.000 m and flickered. Origin, connection points, collision and material names are unchanged.
* `0231_EaveExtension_ClayTile_2m`, the four `0231_RoofVerge_ClayTile` pieces and `1231_EaveExtension_ClayTileVeranda_4m`: the clay tiles at eave and verge now have undersides and side faces; before, one looked through them from the street. Origin, size, connection points, collision and material names are unchanged.
* The four `0231_RoofVerge_ClayTile` pieces: the mortar along the gable now follows the underside of each tile; before, it came up through the tiles as a pale line. Origin, size, connection points, collision and material names are unchanged.
