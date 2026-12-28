## Materials to set up by hand
* `M_BM_PaneGlass` is clear glass (translucent in Unreal), `M_BM_LampGlow` an emissive one.
* `M_BM_TreeCards` is **masked and two-sided**: the opacity sits in the alpha channel of `T_BM_TreeCards_BC.png` (clip value 0.33 to 0.4). Switch on *Preserve Coverage* / alpha coverage for its mip maps.
* Cloth, sails and leaves are two-sided and need no opacity mask.
* `M_BM_PaintBoneWhite_BoatGreen`, `M_BM_SackJute_BathBrown`, `M_BM_CopperPipe_SheetBrown` and `M_BM_IronPaintGreen_MainPipe` use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`.
* `M_BM_BronzeVerdigris` is new: the even green bronze of the round-headed door.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The two moss pieces have one more picture each that shows them on their bridge piece. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 27 files, 22 without a remark, 5 with a notice, no failure. Four notices say that the origin lies outside the body (`1260_PumpHall_RibCoverPlates`, `1116_StoneBridge_PierPipe_OverParapet` and the two moss pieces). That is on purpose: they share the origin of the piece they belong to, so that both go to the same place. The fifth: 248 of the 192,305 triangles of the cabin boat have next to no area. One does not see them; they are only waste.
* **Direction of the faces:** 27 of 27 as meant.
* **Faces in the same plane:** one file. On the cabin boat the corners of the brass window frames share a plane in 40 places, at most 2 cm2 each and 84 cm2 in all. Close up they could flicker.
* **Looking in from outside:** 22 of 27 closed. The two moss pieces are open shells (24 % of the view rays); they lie on a wall and need no back. The two far hills (1.4 and 1.8 %) are partly made of flat tree pictures. `1249_CopperMain_Bay4m` (0.7 %) has open pipe ends, where the next length joins.
* **Wrong corners in flat faces:** none in 200 checked. **Grain across the wood:** none in 36 long boards.
* **Overlaps in the layouts:** each of the seven layouts was checked on its collision bodies, with every intended overlap named. No two pieces stand in each other by accident.
* **Heights in the layouts:** `tools/placement/ground_check.py` compares every plant, tree and stone with the ground, in the four layouts that have a ground grid (`farm`, `river`, `gorge`, `street`). It found five pieces that hung in the air or were buried; they were put right. What is left are four boughs that frame a picture and hang free on purpose. `harbour`, `engine` and `pumphall` have no ground grid and were judged on the pictures.
* **Joints:** measured: the quay pieces of `engine` (14 joints) and the pieces of the gorge (60 joints) meet with 0.00 mm between them, and both ends of a copper main length have the same outline to 0.00 mm. The joints between the glasshouse bays were judged on the pictures only.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are still not the concept pictures.** The table in section 7 says where each one differs. There are no people in them; the library has none.
* `1406_CabinBoat11m_GreenHull` has 192,000 triangles and no lighter levels. The cabin is open and furnished, but nothing in it can be opened or picked up.
* `1140_FarHill_RockyScrub260m` and `_RockyRidge380m` are made of flat tree pictures and a coarse slope. Closer than about 120 m one sees that.
* The colours of the layouts were tuned by eye for the strong orange sun of the pictures. With the light of the game they may not be needed: judge the plain materials there first.
* The two moss pieces are thin shells without a back. They only work on their own bridge piece; seen from behind they are open.
* The clear water of the river picture is a stand-in made in Blender. The game needs its own water material.
* Nobody has measured what the layouts cost in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository.
