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

@TESTS@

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
