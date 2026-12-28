## Materials to set up by hand
* `M_BM_PaneGlass` is clear glass (translucent in Unreal). `M_BM_LampGlow` and the embers are emissive.
* The water meshes need a water material of the game; the textures here are a stand-in.
* Cloth and leaves are two-sided and need no opacity mask.
* New tints, that is the plain material times a colour: `M_BM_PaintedTimber_TownTeal`, `M_BM_LimePlaster_OldMortar`, `M_BM_IronPaintGreen_ValveRed`, `M_BM_TimberWeathered_OldDark`. The values are in `shared/MATERIAL_TINTS.csv`.
* `M_BM_CountryLoaves` is new: crust, flour and cuts of the five loaves. The texture fits these loaves only.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_street_*.png` are Blender renders with stand-in water, haze and ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 22 files, 18 without a remark, 4 with a notice (origin outside the body, on purpose: runnel water, wash-trough water, spouts and arcade parapet are placed at the origin of the piece they belong to), no failure.
* **Direction of the faces:** 22 of 22 as meant.
* **Faces in the same plane:** two files. On the slate roof of `1007` two slates share a plane on 18 cm2. On `1103_WornSlabs_TramTrack4m` the end faces of the rails do (4 places, 20 cm2 in all); the next length covers them.
* **Looking in from outside:** 21 of 22 closed. In `1063_BakeryHouse_StoneBrick` 0.58 % of the view rays meet the back of a side wall, through the shop opening that is left free. With `1063_BakeryFront_TealOven` in place that opening is filled.
* **Wrong corners in flat faces:** six of 337 faces have a slight inward corner, all on the walls of the four houses, at most 10 mm deep. An engine may cut such a face into triangles that stick out by that much; nobody will see it from the street.
* **Grain across the wood:** none in 9 long boards.
* **The layout:** checked on the collision bodies, with every intended overlap named: no two pieces stand in each other by accident. The five measured joints of the paving meet with 0.00 mm between them. `tools/placement/ground_check.py` compared the plants and stones with the ground: only the two plane boughs that frame the picture hang free, on purpose. The layout itself was not walked through.

## Known weak points

* **The picture is still not the concept picture.** Section 6 says where it differs.
* The four houses have 103,000 to 163,000 triangles and no lighter levels. In a row of houses that adds up. For the second row take the houses with textured walls of the other batches.
* The houses cannot be entered. The bakery room is a room to look into: 100,000 triangles, no way in, and its back side is only made to be seen from the counter.
* The slabs repeat every 4 m. On a wide square one sees that; mix in the mended field and turn rows.
* The trough, the riser and the streams only fit each other. The streams end at the water level of `1241_WashTrough_Water6m`.
* The pictures of the pieces below ground level (runnel water, trough water) are shown without a surrounding street.
* Nobody has measured what the layout costs in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.
