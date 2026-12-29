## Materials to set up by hand
* `M_BM_FieldGrass`, `M_BM_TreeCards`: masked, shading model Two Sided Foliage, so that the low sun shines through.
* `M_BM_OldRunwayPaint`: masked paint 4 mm above the concrete.
* `M_BM_LampGlow`: emissive bulbs over the hangar door; add a warm light at each.
* `M_BM_PaneGlass`, `M_BM_AmberGlass`, `M_BM_LampGlass`: see-through glass of the earlier batches.
* `M_BM_FarRiver`: water seen from far, an ordinary surface with its own colour; not for near water.
* New textures: `HangarSheet`, `OldRunwaySlab`, `OldRunwayPaint`, `FieldGrass`, `FarRiver`.
* New tints, that is the plain material times a colour: `M_BM_CopperBrowned_BoardBronze`, `M_BM_OldRunwaySlab_TarJoint`, `M_BM_PaintBoneWhite_AirframeWhite`, `M_BM_PaintBoneWhite_CowlSage`, `M_BM_PineRaw_FreightBoard`, `M_BM_PineRaw_FreightBatten`, `M_BM_SailCanvas_SockOrange`, `M_BM_SailCanvas_SockWhite`, `M_BM_TimberWeathered_Silver`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## 7. The layout
`validation/scenes/airfield/` holds the airfield of the concept picture as a layout file with the positions of all 1,540 pieces (7,488,010 triangles); `previews/_assembly_airfield_*.png` are its pictures. It replaces the airfield of Batch_082. The town pieces lean up by about 3 degrees in it, because the ground there falls less than their own ground does. What still differs from the concept picture:

* the sky is greyer and pinker than the violet sky of the concept picture;
* the ground between the grass pieces is plain olive ground made by the picture script, not a mesh; in the game the landscape has to do that work;
* the hill on the left is darker and nearer;
* there are no people in it, and the wind does not bend the grass.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_airfield_*.png` are Blender renders with stand-in sea, haze and open ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** 31 files imported again into an empty scene: 29 without a remark, 2 with a notice, 0 failures. The notices: on two pieces of freight the rope has a finer texture than the usual range (2.0 and 2.5 times).
* **Direction of the faces:** 31 of 31 as meant.
* **Faces in the same plane:** two pieces, both where strips of the corrugated sheet overlap: 22 cm² on `1412_OldHangar_Bay4m`, 162 cm² on `1412_OldHangar_Front`. Left as it is; if it flickers in the game, tell me.
* **Looking in from outside:** 13 of 31 closed. The other 18 have grass or tree cards, which are single two-sided sheets (0.6 to 9.8 % of the view rays); no hull, wall or crate is open.
* **Wrong corners in flat faces:** none in the 21 faces that the tool could judge.
* **Grain across the wood:** the tool judged only 2 long boards in this batch; none has the grain across.
* **Loose parts:** `loose_air.py` looked for parts that hang 8 mm or more away from everything else. It found the lamps of the far town, 30 mm in front of their walls (that piece is made for 100 m and more), and one iron rod of the freight trolley with 8 mm of air. A rock of the far river that hung 1.9 m above the bank was found this way and put right.
* **The layout:** 1,540 pieces with 197 collision bodies: no two pieces stand in each other except the 8 pairs where it is meant (the list `MEANT` in `scenes.py` names them). `tools/placement/ground_check.py` compared 183 plants and stones with the ground: none hangs free or is buried.

## Known weak points

* **The picture is still not the concept picture.** Section 7 says where it differs.
* The aeroplane has no flying parts that move: flaps, rudder and wheels are fixed.
* The grass is made of cards. From above, close to the ground, one can see that.
* The pieces for the distance have no collision and coarse shapes; from near they look poor.
* Nobody has walked through the layout, and nobody has measured what it costs in the game. There are no lighter levels yet; the aeroplane body (92,572 triangles) and the pilot's view (87,348) are the heaviest pieces.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.
