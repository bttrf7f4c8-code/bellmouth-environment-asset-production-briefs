## Materials to set up by hand
* `M_BM_ClothStripesOchre` and `M_BM_MarketCanvas`: shading model Two Sided Foliage (section 1).
* `M_BM_BladderWeed` has a front on both sides already (two faces back to back); do **not** switch on Two Sided.
* `M_BM_ClearIce`, the lamp glass and the panes: see-through; use the glass of the game if there is one.
* `M_BM_TreeCards` is masked and two-sided, as in Batch_082.
* New tints, that is the plain material times a colour: `M_BM_BladderWeed_Olive`, `M_BM_ChardLeaf_Lettuce`, `M_BM_FarSlope_MeadowGreen`, `M_BM_IronPaintGreen_FarPale`, `M_BM_TimberWeathered_CrateGrey`, `_PierGrey`, `_PileDark` and `_PostBrown`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_market_*.png` are Blender renders with stand-in water, haze and ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 26 files, 17 without a remark, 9 with a notice, no failure. The notices: the origin of four pieces lies up to 2.2 m outside the body on purpose (the pier bents and pile stumps are placed by the pier deck, the cloth by the stall it hangs on); ropes and lettuce leaves carry 2 to 4 times finer texture than usual on six pieces.
* **Direction of the faces:** 26 of 26 as meant.
* **Faces in the same plane:** one file. On `0147_WeedRocks_FlatLedge` weed blades share a plane in three places, 15 cm2 in all. Both carry the same weed; nobody should notice.
* **Looking in from outside:** 24 of 26 closed. `0364_LettuceBasket_Willow` (10.3 % of the view rays) has single, two-sided leaves; the green headland (0.8 %) carries tree pictures on flat cards.
* **Wrong corners in flat faces:** none in the 7 faces that the tool could judge.
* **Grain across the wood:** the tool found no long board of the kind it judges in this batch, so it says nothing about the grain here. In the pictures the grain runs along the timbers.
* **The layout:** tested on the collision bodies and then on the visible meshes, with each intended kind of overlap named (the list `MEANT` in `scenes.py`): no other two pieces stand in each other. As meant, one bent of the pier stands 1.18 m deep in the sand bank. The striped cloth, the canvas swags, the headland and the far hills have no collision body and are not part of this test. `tools/placement/ground_check.py` compared 26 rocks with the ground: none hangs free or is buried. The layout was not walked through.
* **Two of the checking tools were changed with this batch:** `orient_check.py` and `hollow_check.py` misread sheets that have a front on both sides (the weed). They now know two faces on the same three corners. Turned boxes and turned single sheets are still found; that was tried out on small test shapes.

## Known weak points

* **The picture is still not the concept picture.** Section 5 says where it differs.
* The cloth hangs still. For wind it needs a vertex animation or a cloth asset in Unreal.
* `0362_FishBin_BigMackerel` has 132,000 triangles and no lighter levels: one or two next to the player are fine, not a whole row.
* `1378_MarketRow_Behind6m` is made for 6 m distance and more: its fish have a dozen faces.
* The point of land and the glasshouse are made for 50 m and more, and nobody can walk on them.
* Nobody has measured what the layout costs in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.

## Corrections

**29 December 2026.** `1115_OldPier_Span5m`, `1115_OldPier_Span5mMended`, `1378_MarketRow_Behind6m`, `0362_FishBin_BigMackerel`: small parts ended a few millimetres to centimetres short of what carries them. They touch now. Meshes and previews of these pieces are new; pivots, module sizes and materials are unchanged.
