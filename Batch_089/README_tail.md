## Materials to set up by hand
* `M_BM_WoodFlame` (emissive, translucent, about 1800 K) and `M_BM_EmberGlow` (emissive): the fire in the stove. Add a small warm point light in front of the fire door.
* `M_BM_LampGlass`, `M_BM_PaneGlass`, `M_BM_WindowGlass`: see-through glass of the earlier batches.
* `M_BM_HeartLeaf`, `M_BM_HeartLeaf_Young`, `M_BM_FoliageAtlas` and `M_BM_SlubLinen` (curtain): shading model Two Sided Foliage, so that the low sun shines through.
* New textures: `OchreLimewash`, `KitchenGlazes`, `HeartLeaf`, `FarmCrust`, `OpenCrumb`, `WoolTwill`, `SlubLinen`, `TickingGrey`, `WoodFlame`.
* New tints, that is the plain material times a colour: `M_BM_TimberWeathered_KitchenDark`, `_FloorDark`, `_BalconyGrey`, `_TableBrown`, `M_BM_KitchenCopper_OldFlue`, `M_BM_KitchenTimber_ChairHoney`, `_BoardBrown`, `_HornButton`, `M_BM_PaintedTimber_DoorSeaGreen`, `M_BM_WoolTwill_Teal`, `_Rust`, `_DeepRed`, `M_BM_GlazedCream_BlueLine`, `_BrownSalt`, `M_BM_WornSlab_WorktopSlate`, `_MortarDark`, `M_BM_HeartLeaf_Young`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## 7. The layout
`validation/scenes/kitchen/` holds the kitchen of the concept picture as a layout file with the positions of all 1,937 pieces (16,580,814 triangles); `previews/_assembly_kitchen_*.png` are its pictures. It replaces the kitchen of Batch_080. What still differs from the concept picture:

* in the pictures the curtain looks like thick linen; in the concept picture it is thin and the sun shines through it (the Two Sided Foliage material described under *Materials* will make it lighter in Unreal, which I could not check);
* coat and scarf hang stiffer over the chair than in the concept picture;
* the stove stands further to the left, so that the picture cuts it at the edge (it is whole in `_assembly_kitchen_hearth.png`);
* the salt pans in the bay are seen from lower down and look smaller, and the sky is pinker;
* the pictures use a slightly tinted sky and one extra lamp in the room (listed in `layout.json` under `view`), because the fixed low sun alone leaves the back of the room almost black. In Unreal, Lumen will spread the light differently.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_kitchen_*.png` are Blender renders with stand-in water, haze and open ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** 43 files imported again into an empty scene: 30 without a remark, 13 with a notice, 0 failures. The notices: four pieces carry the origin of the piece they belong to, so it lies outside their own body (balcony nets 0.70 m, mattress 0.42 m, coat 0.21 m, balcony railing 0.10 m); seven pieces have a finer texture than the usual range (2 to 5.5 times); at the two kitchen walls and the floor the seam test finds no matching points on the opposite end, because the ends are closed.
* **Direction of the faces:** 43 of 43 as meant.
* **Faces in the same plane:** one place of 31 cm² on `1008_HarbourHouse_LongSlateRoof`, below the ground; left as it is.
* **Looking in from outside:** 39 of 43 closed. The three pots of heart leaf (13 to 23 % of the view rays) and the tall lavender pot (4 %) have single, two-sided leaves.
* **Wrong corners in flat faces:** none in the 113 faces that the tool could judge.
* **Grain across the wood:** the tool judged only 6 long boards in this batch; none has the grain across.
* **Loose parts:** `loose_air.py` looked for parts that hang 8 mm or more away from everything else: 8 small parts on 4 pieces (single leaves, a loop of net); you have to look for them to see them, so they stay.
* **The layout:** 1,937 pieces with 967 collision bodies: no two pieces stand in each other except the 164 pairs where it is meant (the list `MEANT` in `scenes.py` names them). `tools/placement/ground_check.py` compared 1,844 plants and stones with the ground: none hangs free or is buried.

## Known weak points

* **The picture is still not the concept picture.** Section 7 says where it differs.
* The cupboard is closed and fixed; the stove door does not open.
* Coat, curtain and nets do not move. For a moving curtain use the cloth tool of the game.
* The two houses are closed shells; their walls carry the stone as a texture, not as blocks.
* Nobody has walked through the layout, and nobody has measured what it costs in the game. There are no lighter levels yet; the rosemary (44,968 triangles) and the hanging net (49,888) are the heaviest small things.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python kt_drape_sim.py` computes the drapes anew (a few minutes; the result differs a little from run to run). `python scenes.py` places, checks and renders the layout; it needs the whole repository.
