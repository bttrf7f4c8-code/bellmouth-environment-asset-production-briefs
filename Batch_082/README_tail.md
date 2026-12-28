
## Materials to set up by hand
* `M_BM_TreeCards` is **masked and two-sided**: the opacity sits in the alpha channel of `T_BM_TreeCards_BC.png` (clip value 0.33 to 0.4). Switch on *Preserve Coverage* / alpha coverage for its mip maps, otherwise the trees thin out in the distance. The cards are meant for more than about 80 m; closer than that one sees that they are flat.
* `M_BM_WaterSurface` and `M_BM_WaterfallSheet` are **water shaders**, as in Batch_033: the vertex colour carries depth (R), foam (G) and speed (B); the manifest names the helper maps. Without movement the falls look like corrugated sheet.
* `M_BM_ClearIce` is a clear, refracting material without textures (index of refraction 1.31), `M_BM_LampGlow` an emissive one.
* Leaves are real leaf shapes in two-sided materials; they need no opacity mask.
* Materials with a tint in their name use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`. Some layouts tint a material further (`view.tint` in their `layout.json`): use a material instance.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. Water is shown together with the piece it belongs to. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 39 files, 27 without a remark, 12 with a notice, no failure. The notices: on nine pieces the origin lies outside the body, on purpose, because it shares the origin of the piece it belongs to (stream, net gallery, market cloth, low shore town, channel, first pier of the wash place); on six pieces of rope and net the fibre texture is 2.4 to 3.7 times denser than its nominal size, so that thin twine does not show single coarse fibres.
* **Direction of the faces:** 39 of 39 as meant.
* **Faces in the same plane:** one file. On `1010_FarTown_FlatQuarter190m` two house backs share a plane for 0.28 m2 in all. It is a backdrop seen from the other side; from behind it could flicker there.
* **Looking in from outside:** 20 of 39 closed. Sixteen others are tree pictures, woods, far towns and far hills (0.6 to 6.2 % of the view rays): they are made of flat cards or have no backs, and are meant for the distance. The two garden streams (1.6 and 1.8 %) are open at their ends, where the next piece joins. `1260_PumpHall_WideBasin_MainBay` (1.5 %) has an open pipe end, where the main joins.
* **Wrong corners in flat faces:** none. **Grain across the wood:** no long boards in this batch.
* **Overlaps in the layouts:** each layout was checked on its collision bodies, with every intended overlap named, and what was left over was measured on the visible meshes: no two pieces stand in each other by accident. (The check of Batch_079 and Batch_080 had let everything pass; see there.) Pairs that overlap on purpose, such as plants in the ground or walls in a bank, are counted in `layout_check.json`.
* **Heights in the layouts:** an overlap check does not notice a stone that hangs in the air. `tools/placement/ground_check.py` compares every plant, tree and stone with the ground of its layout. It found 166 of them at wrong heights in an earlier state of the `river` layout, up to 15 m off, and a few on the farm and the airfield; that was put right before this batch was published. What it still reports are pieces that hang or stand on something else on purpose (boughs, climbers, a stone on a stone) and reeds, whose roots lie under water a little above the bed.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are still not the concept pictures.** The table in section 7 says where each one differs. There are no people in them; the library has none.
* Every tree of the cards has two pictures, front and side; the back of a card shows the same picture mirrored. That is for the distance only.
* `0362_FishCounter_SilverMackerelInLumpIce` has 132,000 triangles, most of them in the lumps of ice. Use it where one stands in front of it, and `0362_FishCounter_MackerelOnIce` of Batch_074 further away.
* The far towns have no backs and no streets one could enter. They are for distances of more than about 60 m.
* The colours of the layouts were tuned by eye for the strong orange sun of the pictures. With the light of the game they may not be needed: judge the plain materials there first.
* The layouts hold up to 2,000 pieces and many millions of triangles; nobody has measured what they cost in the game. `Batch_081` has lighter plants for them.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python make_ledges.py` measures the ledges of the gorge walls again (`gorge_ledges.json`). `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository.
