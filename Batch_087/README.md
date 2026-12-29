# Batch_087 - Fish market by the pier

Pieces for the market concept picture: a stall with lashed posts and billowing striped cloth, big fresh fish on ice, large pears, baskets, a hanging scale, an old timber pier with weed on its piles, and the green point of land across the water. **26 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. The stall
| Piece | Place at | What it is |
|---|---|---|
| `0379_LashedStall_Frame` | 0, 0, 0 | frame 4.2 x 2.45 m: two thick posts with rope on the left, two green iron columns behind; the right-hand front corner stays open. 2.55 m clear under the pole. Four hooks: connection points `hook_1` to `hook_4` |
| `0379_LashedStall_BillowingCloth` | same as the frame | striped cloth, sags between the beams, falls over the front pole in waves |
| `0264_MarketLamp_PrismGlass` | on a hook | green lamp with a skirt of ribbed glass; point light of about 2700 K at the connection point `light` |
| `0363_ChainScale_WideBrassPan` | on a hook | scale with a long chain and a brass pan 0.48 m wide, one mackerel in it; 1.33 m long |
| `0379_CanvasSwags_Cream5m` | on the frame at z = 2.985 | cream canvas in deep folds, roof for the rows behind |
| `0379_CornerSail_TwoPosts` | see its connection point `tie` | three-cornered cream sail between two posts; the free corner is tied to a cross beam |
| `1378_MarketRow_Behind6m` | rows 6 m long | simple stalls with goods for the middle distance |

**Cloth in Unreal:** give `M_BM_ClothStripesOchre` and `M_BM_MarketCanvas` the shading model Two Sided Foliage, so that the low sun shines through. The cloth has no collision and does not move.

## 2. Goods
| Piece | What it is |
|---|---|
| `0362_FishBin_BigMackerel` | plank bin on legs, 1.50 x 0.92 m, thirteen mackerel of 54 to 60 cm on lump ice, bladder weed over the edges |
| `0362_Mackerel_BigSingle` | one mackerel for a pan, board or basket |
| `0361_PearCrate_LargePears`, `0364_PearBasket_Willow` | large pears with leaves, in a crate and in a basket |
| `0364_LettuceBasket_Willow` | basket lined with sackcloth, nine heads of loose lettuce |
| `0368_PaperBag_BrownOpen` | full, crumpled brown bag, still open |
| `0363_BrassWeight_OnBlock` | brass weight with two small ones |
| `0386_StavePail_Small` | small empty pail |

`M_BM_ClearIce` is see-through. Where that costs too much, give the slot an opaque pale blue material with roughness 0.1.

## 3. The old pier
Same height, width and length as the walk `1115_TrestleWalk` of Batch_072, so both kinds join. Spans are 5 m long and 2.97 m clear between the rails; a bent stands under every joint. Water level and heights follow the harbour (quay 0, high water -0.90, low water -2.40).

| Piece | Use |
|---|---|
| `1115_OldPier_Span5m` | grey boards, square posts, heavy hand rail; turn every second one by 180 degrees |
| `1115_OldPier_Span5mMended` | the same with two mended boards and a splinted rail |
| `1115_OldPier_BentWeedPiles` | plain bent: three crooked piles, eaten thin and grown over between the tides |
| `1115_OldPier_BentRakedStruts` | strong bent with four struts, for every third or fourth joint |
| `1115_OldPier_PileStumps` | four stumps of an older pier |

## 4. Shore and point of land
| Piece | Use |
|---|---|
| `0147_WeedRocks_LongBoulder`, `_Cluster`, `_FlatLedge` | rocks under bladder weed, for the strip between high and low water; scale them down to 0.35 where they lie close to the player |
| `0149_LowTideSandBank_17m` | sand bank with ripples and pools, top 0.30 m above the water |
| `1140_NearHeadland_MeadowPoint200m` | point of land across the water, 200 x 118 m: rocky shore, meadow, wood along the top. Trees are crossed cards. For 60 m and more; no collision |
| `1216_ShoreGlasshouse_14m` | glasshouse for the points `glasshouse_1` to `glasshouse_3` of the headland. The plants are painted on the panes. For 50 m and more |

## 5. The layout
`validation/scenes/market/` holds the market of the concept picture as a layout file with the positions of all 110 pieces (3,530,446 triangles); `previews/_assembly_market_*.png` are its pictures. It replaces the market of Batch_082. What still differs from the concept picture:

* **Life:** no people and no riders; the library has none. In the concept picture they fill a third of the view.
* **Fish bin:** it stands a little further away and shows fewer fish than in the concept picture.
* **Scale:** nobody holds it, so it hangs from the stall and is seen from the side, darker than in the concept picture.
* **Rows behind:** fewer lamps, less canvas and simpler goods.
* **Headland:** the shore is less rocky, the wood is made of flat tree pictures.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1115_OldPier_Span5m | companion | 5 x 3.55 x 1.62 | 5 x 0 x 0 | 48,008 | 3 | start of the span on the centre line, z = 0 on the deck; runs along +X |
| ORRA-1115_OldPier_Span5mMended | companion | 5 x 3.56 x 1.59 | 5 x 0 x 0 | 51,992 | 3 | start of the span on the centre line, z = 0 on the deck; runs along +X |
| ORRA-1115_OldPier_BentWeedPiles | companion | 0.63 x 4.34 x 4.88 | one-off | 30,808 | 6 | under the joint of two spans, on the centre line at deck height |
| ORRA-1115_OldPier_BentRakedStruts | companion | 3.84 x 4.34 x 4.88 | one-off | 43,200 | 12 | under the joint of two spans, on the centre line at deck height |
| ORRA-1115_OldPier_PileStumps | companion | 3.21 x 0.77 x 3.35 | one-off | 22,524 | 4 | middle of the row at the height of the pier deck (z = 0), so it takes the same height as the pier |
| ORRA-0379_LashedStall_Frame | companion | 5.17 x 3.28 x 2.99 | one-off | 53,610 | 9 | middle of the footprint on the ground; the customer stands at -Y (Unreal: +Y) |
| ORRA-0379_LashedStall_BillowingCloth | companion | 5.67 x 3.8 x 0.66 | one-off | 27,080 | 0 | same as ORRA-0379_LashedStall_Frame: put both at one place with one yaw |
| ORRA-0379_CanvasSwags_Cream5m | companion | 5.47 x 3.04 x 0.63 | one-off | 17,724 | 0 | middle of the canvas at the height of its poles: hang the poles on frames, walls or posts about 2.6 m above the ground |
| ORRA-0379_CornerSail_TwoPosts | companion | 4.05 x 4.97 x 4.71 | one-off | 22,408 | 2 | foot of the first post on the ground; the second post stands 2.9 m along +X |
| ORRA-0264_MarketLamp_PrismGlass | companion | 0.36 x 0.36 x 0.38 | one-off | 9,660 | 2 | top of the ring; hang it on a hook of the frame |
| ORRA-1378_MarketRow_Behind6m | companion | 6.8 x 2.99 x 2.78 | one-off | 75,802 | 9 | middle of the row on the ground; customers at -Y (Unreal: +Y) |
| ORRA-0362_FishBin_BigMackerel | companion | 1.62 x 1.03 x 0.91 | one-off | 132,040 | 1 | middle of the bin on the ground |
| ORRA-0362_Mackerel_BigSingle | companion | 0.54 x 0.13 x 0.06 | one-off | 1,588 | 1 | under the middle of the fish, on what it lies on |
| ORRA-0361_PearCrate_LargePears | companion | 0.76 x 0.5 x 0.45 | one-off | 34,272 | 2 | middle of the underside |
| ORRA-0364_PearBasket_Willow | companion | 0.56 x 0.44 x 0.37 | one-off | 31,190 | 1 | middle of the foot |
| ORRA-0364_LettuceBasket_Willow | companion | 0.79 x 0.56 x 0.42 | one-off | 53,859 | 1 | middle of the foot |
| ORRA-0368_PaperBag_BrownOpen | companion | 0.34 x 0.25 x 0.37 | one-off | 18,372 | 1 | middle of the foot |
| ORRA-0363_ChainScale_WideBrassPan | companion | 0.53 x 0.48 x 1.34 | one-off | 21,168 | 2 | top of the upper ring: hang it on a hook or a pole; the underside of the pan is 1.33 m below |
| ORRA-0363_BrassWeight_OnBlock | companion | 0.17 x 0.13 x 0.17 | one-off | 2,324 | 2 | middle of the underside |
| ORRA-0386_StavePail_Small | companion | 0.21 x 0.21 x 0.17 | one-off | 4,052 | 1 | middle of the foot |
| ORRA-0147_WeedRocks_LongBoulder | companion | 4.65 x 2.91 x 1.3 | one-off | 26,597 | 2 | middle on the sand; sink it 5 to 15 cm on uneven ground |
| ORRA-0147_WeedRocks_Cluster | companion | 4.33 x 2.73 x 1.16 | one-off | 30,158 | 6 | middle on the sand; sink it 5 to 15 cm on uneven ground |
| ORRA-0147_WeedRocks_FlatLedge | companion | 5.11 x 3.01 x 0.61 | one-off | 43,217 | 2 | middle on the sand; sink it 5 to 10 cm on uneven ground |
| ORRA-0149_LowTideSandBank_17m | companion | 17 x 7.2 x 0.71 | one-off | 20,930 | 7 | middle of the bank at the low-water line: put z = 0 at the water level (harbour datum -2.40, or a little above) |
| ORRA-1140_NearHeadland_MeadowPoint200m | companion | 202.75 x 118 x 32.33 | one-off | 48,340 | 0 | middle of the front shore at mean water level (z = 0; the foot goes down to -4.2 m); the land rises towards +Y |
| ORRA-1216_ShoreGlasshouse_14m | companion | 14.26 x 6.86 x 6.05 | one-off | 1,566 | 1 | middle of the floor at ground level |

### Notes per asset

* **ORRA-1115_OldPier_Span5m**: Span of the old pier: uneven grey boards, thick square posts, heavy hand rail. 5 m long, 2.97 m clear between the rails. Stand a bent under every joint. Same height, width and length as ORRA-1115_TrestleWalk_Span5m of Batch_072, so both kinds join; turn every second span by 180 degrees.
* **ORRA-1115_OldPier_Span5mMended**: Mended span: two boards pieced together with new timber, the left-hand rail splinted and bound with rope. 5 m long, 2.97 m clear between the rails. Stand a bent under every joint. Same height, width and length as ORRA-1115_TrestleWalk_Span5m of Batch_072, so both kinds join; turn every second span by 180 degrees.
* **ORRA-1115_OldPier_BentWeedPiles**: Plain bent: three thick crooked piles under a double cap beam, crossed braces. Between the tides the piles are eaten thin and wrapped in bladder weed, barnacles above. Piles reach -5.2 m; on the beach they may disappear in the sand. Fits the spans of this batch and those of ORRA-1115_TrestleWalk.
* **ORRA-1115_OldPier_BentRakedStruts**: Strong bent: double waling just above low water and four struts that hold up both neighbouring spans 1.6 m from the joint. For every third or fourth joint. Between the tides the piles are eaten thin and wrapped in bladder weed, barnacles above. Piles reach -5.2 m; on the beach they may disappear in the sand. Fits the spans of this batch and those of ORRA-1115_TrestleWalk.
* **ORRA-1115_OldPier_PileStumps**: Four stumps of an older pier with weed and barnacles, tops between -0.85 and -1.72 m. For the shallows beside the pier.
* **ORRA-0379_LashedStall_Frame**: Market frame 4.2 x 2.45 m. Two thick timber posts with rope lashings on the left, two green iron columns at the back; three cross beams reach out over the counter and carry the front pole, so the right-hand front corner stays open. Clear height 2.55 m under the pole. Four hooks (connection points hook_1 to hook_4) for lamps and the hanging scale.
* **ORRA-0379_LashedStall_BillowingCloth**: Striped cloth over the lashed frame: rests on the cross beams, sags between them and falls over the front pole in deep waves; the loose right-hand corner lifts in the wind. 5.4 m wide. The low sun should shine through it: use the shading model Two Sided Foliage with the base colour as subsurface colour. Without collision.
* **ORRA-0379_CanvasSwags_Cream5m**: Cream canvas over 4 poles, 5.2 x 2.4 m, with deep bellies between them, patches and cords. Roof for the rows of stalls behind the first one. Without collision (too high to walk into at 2.6 m).
* **ORRA-0379_CornerSail_TwoPosts**: Three-cornered cream sail for the edge of a market or a terrace: two posts with guy ropes, the free corner goes with a rope to the connection point tie (1.0 m along +X, 3.3 m in front, 2.76 m up), for example the end of a cross beam of ORRA-0379_LashedStall_Frame. The posts go 1.25 m deep so that they can stand on a slope. Clear height 2.3 m in the middle. Two Sided Foliage as shading model lets the low sun shine through.
* **ORRA-0264_MarketLamp_PrismGlass**: Large market lamp: green enamel housing with a flat brim 0.36 m wide and a flared skirt of ribbed prism glass, open below. 0.38 m long. Point light of about 2700 K at the connection point `light`.
* **ORRA-1378_MarketRow_Behind6m**: Row of market stalls for the middle distance, 6 m long: canvas on poles, plank tables, boxes with fish, pears, onions and greens in simple form. The next row joins 6 m further on (both share the posts at the joint: leave them or bury one). For the front use ORRA-0379_LashedStall_Frame with single goods.
* **ORRA-0362_FishBin_BigMackerel**: Old plank bin on legs, 1.50 x 0.92 m, edge at 0.84 m, with thirteen big fresh mackerel (54 to 60 cm with the tail, blue backs) on lump ice and bladder weed over three edges. Fits where ORRA-0362_FishCounter_SilverMackerelInLumpIce of Batch_082 stands. Customers at -Y (Unreal: +Y). M_BM_ClearIce is see-through; where that costs too much give the slot an opaque pale blue material with roughness 0.1.
* **ORRA-0362_Mackerel_BigSingle**: One fresh mackerel, 0.53 m with its tail, back towards +Y (Unreal: -Y). For the pan of ORRA-0363_HangingScale_PanWithFish, a board or a basket.
* **ORRA-0361_PearCrate_LargePears**: Old plank crate, 0.74 x 0.50 m, heaped with large ripe pears (about 13 cm long), leaves between them.
* **ORRA-0364_PearBasket_Willow**: Oval willow basket, 0.54 x 0.42 m, with large pears and leaves.
* **ORRA-0364_LettuceBasket_Willow**: Willow basket lined with sackcloth, 0.68 x 0.52 m, with nine heads of loose lettuce.
* **ORRA-0368_PaperBag_BrownOpen**: Brown paper bag, full, crumpled, its neck gathered and still open, 0.31 x 0.22 x 0.33 m. For counters, baskets and tables.
* **ORRA-0363_ChainScale_WideBrassPan**: Hanging scale with a long chain, brass spring balance and a wide beaten brass pan, 0.48 m across, with one mackerel in it. 1.33 m long. For a swinging scale rotate it about the pivot.
* **ORRA-0363_BrassWeight_OnBlock**: Brass weight with a knob, 0.13 m high, and two small ones on a worn wooden block. For the counter beside the scale.
* **ORRA-0386_StavePail_Small**: Small stave pail with willow hoops, 0.20 m wide, 0.17 m high, empty. For bait, ice or brine beside the fish.
* **ORRA-0147_WeedRocks_LongBoulder**: Boulder of 2.8 x 1.7 m under thick bladder weed with two small ones beside it. For the strip between high and low water (z -0.9 to -2.4 at the harbour datum).
* **ORRA-0147_WeedRocks_Cluster**: Six boulders close together, 3.7 x 2.1 m, more or less grown over with bladder weed; the tallest one stays half bare. For the strip between high and low water.
* **ORRA-0147_WeedRocks_FlatLedge**: Flat ledge of rock, 4.6 x 2.5 m and 0.35 m high, almost hidden under bladder weed. For the strip between high and low water.
* **ORRA-0149_LowTideSandBank_17m**: Sand bank that falls dry at low tide, 17 x 7 m, top 0.30 m above the water: ripple marks, two shallow pools, washed-up weed. The rim runs 0.36 m down under the water. Gulls and waders like it (ORRA-0421).
* **ORRA-1140_NearHeadland_MeadowPoint200m**: Headland across the water, 200 x 118 m, about 25 m high with the wood: low rocky shore, open meadow that rises gently with three level places for ORRA-1216_ShoreGlasshouse_14m (connection points glasshouse_1 to 3), 161 trees and 17 bushes made of crossed cards, 206 rocks. 12 % of the ground faces are rock. For 60 m and more.
* **ORRA-1216_ShoreGlasshouse_14m**: Glasshouse with a pitched roof and a raised vent along the ridge, 14 x 6.6 m, 5.7 m high, the plants inside are painted on the panes. For 50 m and more, cannot be entered; close up use the parts ORRA-1216_LongGlasshouse of Batch_084.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BagPaper | 0.5 | 1024 px |  |
| M_BM_BladderWeed | 0.2 | 1024 px |  |
| M_BM_BladderWeed_Olive | 0.2 | 1024 px | 0.66 x 0.56 x 0.4, everywhere |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ChardLeaf_Lettuce | 1.0 | 1024 px | 1.55 x 1.38 x 1.1, everywhere |
| M_BM_ClearIce | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_ClothStripesOchre | 1.0 | 1024 px |  |
| M_BM_FarGlassPanes | 16.0 | 1024 px |  |
| M_BM_FarRock | 40.0 | 1024 px |  |
| M_BM_FarSlope_MeadowGreen | 32.0 | 1024 px | 1.12 x 1.5 x 0.95, everywhere |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_IceSlush | 0.3 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_FarPale | 1.0 | 1024 px | 2.6 x 2.3 x 2.1, everywhere |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_MarketCanvas | 1.0 | 1024 px |  |
| M_BM_RiverPebbles | 2.0 | 2048 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_ShoreRock | 2.0 | 2048 px |  |
| M_BM_SkinMackerelBlue | picture atlas | 2048 px |  |
| M_BM_SkinMackerelSilver | picture atlas | 2048 px |  |
| M_BM_SkinPearGolden | picture atlas | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_CrateGrey | 2.0 | 2048 px | 0.54 x 0.47 x 0.4, everywhere |
| M_BM_TimberWeathered_PierGrey | 2.0 | 2048 px | 0.6 x 0.63 x 0.66, everywhere |
| M_BM_TimberWeathered_PileDark | 2.0 | 2048 px | 0.34 x 0.335 x 0.3, everywhere |
| M_BM_TimberWeathered_PostBrown | 2.0 | 2048 px | 0.6 x 0.46 x 0.35, everywhere |
| M_BM_TreeCards | picture atlas | 2048 px |  |
| M_BM_WetSand | 2.0 | 2048 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 17 passed clean, 9 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1115_OldPier_Span5mMended: texel_density: M_BM_RopeFibre: 2.42x the density its 0.125 m tile implies
* ORRA-1115_OldPier_BentWeedPiles: pivot: origin is 0.325 m outside the bounds
* ORRA-1115_OldPier_BentRakedStruts: pivot: origin is 0.325 m outside the bounds
* ORRA-1115_OldPier_PileStumps: pivot: origin is 0.850 m outside the bounds
* ORRA-0379_LashedStall_Frame: texel_density: M_BM_RopeFibre: 2.11x the density its 0.125 m tile implies
* ORRA-0379_LashedStall_BillowingCloth: pivot: origin is 2.219 m outside the bounds
* ORRA-0379_LashedStall_BillowingCloth: texel_density: M_BM_RopeFibre: 3.41x the density its 0.125 m tile implies
* ORRA-0379_CanvasSwags_Cream5m: texel_density: M_BM_RopeFibre: 3.55x the density its 0.125 m tile implies
* ORRA-0379_CornerSail_TwoPosts: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-0364_LettuceBasket_Willow: texel_density: M_BM_ChardLeaf_Lettuce: 4.13x the density its 1.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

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
