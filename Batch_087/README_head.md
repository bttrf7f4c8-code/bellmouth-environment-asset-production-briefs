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

