## Materials to set up by hand
* `M_BM_WaterSurface` is a **water shader**, as in Batch_033: the vertex colour carries depth (R), foam (G) and speed (B); the manifest names the helper maps.
* `M_BM_SkyTwilight` is **unlit**: the panorama goes into Emissive. The dome faces inwards. Switch off its shadows and leave it out of the distance fields.
* `M_BM_FoliageAtlas` and the other leaf materials are **opaque and two-sided**: the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* Materials with a tint in their name (`..._Ochre`, `..._DeepGreen`) use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`. The kitchen layout also tints the plaster of its walls (`view.tint` in its `layout.json`): use a material instance.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. A water piece is shown together with its bed. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 30 files, 21 without a remark, 9 with a notice, no failure. The notices: on six pieces the origin lies 0.15 to 2.42 m outside the body, on purpose, because they share the origin of the piece they belong to; on the fish boxes about 1.5 % of the triangles have no area in the texture, and the skin of a mackerel is about 5 times as fine as its tile size says; the earth under the chard is 3 times as fine.
* **Direction of the faces:** 30 of 30 as meant (the sky dome faces inward on purpose).
* **Faces in the same plane:** none.
* **Looking in from outside:** 19 of 30 closed. The dome is meant to be seen from inside. The pool basin (3.3 % of the view rays), the bed of the torrent (4.3 %), the channel pieces, the bell headland and the chard row are open below or at the ends, where ground, rock or the next piece covers them. The clamped pipe is open at the end that goes into the wall. The moss curtains (7 and 10 %) have an open upper edge, which goes into the rock. The bough is closed; the check looks through leaf textures, and its cut end uses one.
* **Wrong corners in flat faces:** none. **Grain across the wood:** the check found no long boards in this batch, so there was nothing to test.
* **Overlaps in the layouts (corrected after delivery):** this line used to say that no two pieces stand in each other by accident. **That was wrong.** The check had been told that every overlap was meant. Looked at again on the visible meshes, 27 pairs overlap that should not (engine 1, farm 2, garden 16, gorge 1, harbour 1, market 4, street 2), by 3 to 39 cm. Most are garden paving; the ones you would notice are two street houses, boulders in the trestle bridge, a crate in a clay pot and a shorebird on a boulder. The list is `validation/layout_overlaps.json`. The meshes are not affected. **Use the layouts of Batch_082 instead; they are corrected.**
* **Corrected after delivery:** in the `farm` layout the two copper wall pipes (`0247_WallPipe`) ran down into the ground; now they go up the wall. The farm pictures still show the old position; Batch_082 has the layout with new pictures. `1153_SpringGrotto_ThreeArchFront`: the stones under its three arches leaned against each other; now they lie along the arch. Outer size, collision, materials and connection points are unchanged; import the mesh again if you already have it.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are not the concept pictures.** The table in section 7 says where each one differs. They show that the pieces fit together and where something is still missing; Batch_080 fills a part of these gaps.
* `1127_SpringGrotto_Overhang` has 291 000 triangles, the bell headland 258 000. They are meant for Nanite.
* Turf and meadow patches have 53 000 to 88 000 triangles each and are used by the hundred. There are no light versions yet, and nobody has measured what they cost in the game.
* The ground, the water and the haze in the pictures are stand-ins. The water has no foam of its own except where a water piece brings it.
* The falls in the pump hall layout look like corrugated sheet as long as nothing moves them. They need a water material.
* The sky is one still picture. It has no moving clouds and no change of light.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python make_sky.py` paints the sky again. `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository, and `gorge_ground.json` holds the 899 level spots measured on the gorge pieces.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1153_SpringGrotto_ThreeArchFront`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
