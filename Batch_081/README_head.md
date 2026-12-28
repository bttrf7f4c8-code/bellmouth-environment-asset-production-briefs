# Batch_081 - Lighter levels of detail for the plants that are placed most

**These are no new designs and no new catalogue rows.** Each mesh is a lighter version of a plant you already have: 41 plants, two levels each, 82 meshes. In the twelve layouts of the concept pictures ten plants make up about 69 % of all triangles; this batch takes care of these ten and of the other trees, hedges and flower beds that stand in groups.

* **LOD 1** has about 37 % of the triangles, **LOD 2** about 11 %.
* Names: `ORRA-0162_MatureBroadOak_LOD1.fbx` belongs to `ORRA-0162_MatureBroadOak` of Batch_007. `lod_plan.json` lists every pair with its batch, distance and screen size.
* Pivot, scale, order and names of the material slots, UVs, vertex colours and wind data (second UV set) are the ones of level 0. **No new materials.** The textures in this folder are the same files as in the source batches; do not import them twice.
* No collision: the engine takes it from level 0.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## 1. Do you need them?
**Only where Nanite is off for these plants.** Nanite makes its own levels and does not use these meshes. The leaves are cut out as real shapes, no opacity mask is used; whether Nanite or these levels are faster for them on your machines has not been measured, not by me and not here. Try one meadow both ways and look at the GPU time before you attach all of them.

## 2. How they were made
`tools/leaf_lod` takes whole leaves away, spread evenly over the crown, and enlarges the ones that stay. Stalk, leaves and flower of one shoot go together, so no flower is left hanging in the air. Grass blades and needles get wider first and longer only when that is not enough. Stalks and hanging twigs keep their place and length and only get thicker, fruit grows by half at most, and nothing leaves the outline of the plant by more than 3 %. Where outer leaves were taken away, the lighter mesh is smaller than level 0, by 8 % of the plant's size at most (`1200_FullMeadow_3m_LOD2`). Trunk and branches are simplified on their own; at LOD 2 twigs below 0.5 m are gone.

`calibrate.py` then drew level 0 and the lighter mesh from four sides, in the same light, at the size they have on the screen where the level takes over, and set the growth of the leaves so that both cover the same area. Three numbers per mesh are in `validation/lod_compare.csv`:

| Number | Meaning | Good is |
|---|---|---|
| `cover` | pixels the lighter mesh covers, divided by those of level 0 | 1.00 |
| `shape` | how far the two outlines overlap | 1.00; loose, thin crowns come out lower, because single leaves stand elsewhere |
| `colour_difference` | difference of the mean colour, 0 to 255 | 0 |

<!-- TABLE -->
| Plant | Batch | Triangles 0 / 1 / 2 | LOD 1 from, screen size | LOD 2 from, screen size | cover 1 / 2 | shape 1 / 2 | colour 1 / 2 |
|---|---|---|---|---|---|---|---|
| 0161_WindShapedOak | 007 | 80,320 / 30,312 / 9,767 | 17.0 m, 0.395 | 30.0 m, 0.224 | 1.012 / 1.0 | 0.932 / 0.9 | 1.6 / 4.3 |
| 0162_MatureBroadOak | 007 | 174,722 / 64,909 / 21,061 | 26.0 m, 0.462 | 45.6 m, 0.264 | 1.011 / 1.015 | 0.906 / 0.873 | 1.4 / 4.0 |
| 0164_TwistedSaltPine | 007 | 65,811 / 24,838 / 7,817 | 14.8 m, 0.423 | 26.3 m, 0.238 | 1.006 / 1.0 | 0.952 / 0.909 | 0.5 / 1.5 |
| 0165_TallNarrowSpruce | 007 | 132,733 / 49,796 / 15,740 | 12.5 m, 0.861 | 22.3 m, 0.483 | 1.006 / 0.996 | 0.876 / 0.847 | 0.2 / 2.3 |
| 0166_OrchardTree | 007 | 60,145 / 22,900 / 6,948 | 13.8 m, 0.317 | 25.1 m, 0.174 | 1.01 / 1.003 | 0.878 / 0.832 | 1.7 / 4.9 |
| 0167_PollardStreetTree | 007 | 34,180 / 12,704 / 4,118 | 20.0 m, 0.29 | 35.0 m, 0.166 | 1.015 / 1.001 | 0.924 / 0.888 | 1.4 / 4.7 |
| 0168_LowSpreadingTree | 007 | 109,269 / 41,491 / 13,570 | 19.8 m, 0.43 | 34.6 m, 0.246 | 1.012 / 1.0 | 0.931 / 0.904 | 1.6 / 5.3 |
| 0170_LeaningWillow | 007 | 74,298 / 27,987 / 7,870 | 14.0 m, 0.587 | 26.4 m, 0.311 | 1.002 / 1.012 | 0.789 / 0.741 | 3.5 / 4.8 |
| 0171_WetlandShrub | 007 | 18,776 / 6,932 / 1,916 | 10.8 m, 0.267 | 20.5 m, 0.141 | 0.993 / 1.013 | 0.822 / 0.761 | 1.8 / 1.6 |
| 0173_PaleShadeTree | 007 | 63,029 / 22,778 / 4,380 | 12.3 m, 0.618 | 28.0 m, 0.272 | 1.005 / 0.989 | 0.799 / 0.737 | 0.3 / 5.4 |
| 0174_SunwardTree | 007 | 97,167 / 36,620 / 11,789 | 19.8 m, 0.424 | 34.9 m, 0.241 | 1.0 / 0.999 | 0.912 / 0.873 | 2.4 / 5.8 |
| 0179_ThinBirch | 007 | 29,737 / 11,341 / 4,038 | 13.6 m, 0.562 | 22.8 m, 0.335 | 1.011 / 0.999 | 0.762 / 0.678 | 1.0 / 4.4 |
| 0180_WindbreakHedge_2m | 007 | 49,746 / 18,729 / 6,198 | 12.5 m, 0.209 | 21.7 m, 0.12 | 0.987 / 0.997 | 0.944 / 0.911 | 1.1 / 1.9 |
| 0661_LowWindOak | 030 | 30,828 / 11,536 / 3,888 | 13.4 m, 0.231 | 23.0 m, 0.135 | 0.997 / 1.014 | 0.904 / 0.861 | 2.3 / 4.4 |
| 0662_SlimYoungOak | 030 | 50,599 / 19,224 / 6,193 | 21.0 m, 0.289 | 37.1 m, 0.163 | 1.0 / 0.999 | 0.911 / 0.873 | 2.2 / 5.4 |
| 0679_ThreeStemBirch | 030 | 29,532 / 11,545 / 3,832 | 11.5 m, 0.46 | 20.0 m, 0.265 | 1.013 / 1.0 | 0.788 / 0.715 | 1.1 / 2.5 |
| 1161_LyingCoastOak | 030 | 122,607 / 46,059 / 14,593 | 18.8 m, 0.539 | 33.4 m, 0.303 | 1.015 / 1.0 | 0.922 / 0.891 | 1.0 / 4.0 |
| 1162_HollowGiantOak | 030 | 202,791 / 75,019 / 23,658 | 29.1 m, 0.479 | 51.7 m, 0.269 | 1.012 / 0.998 | 0.919 / 0.892 | 0.9 / 4.1 |
| 1164_RockPine_EightPads | 030 | 101,620 / 37,845 / 11,763 | 18.8 m, 0.614 | 33.8 m, 0.341 | 1.007 / 1.002 | 0.947 / 0.91 | 0.5 / 1.5 |
| 1165_RidgeSpruce_TwoTops | 030 | 110,962 / 41,173 / 12,509 | 19.0 m, 0.766 | 34.5 m, 0.422 | 1.0 / 0.989 | 0.855 / 0.818 | 0.4 / 1.8 |
| 1168_MeetingTree_FlatRoof | 030 | 148,618 / 55,622 / 18,317 | 24.6 m, 0.513 | 42.9 m, 0.294 | 1.012 / 1.0 | 0.947 / 0.925 | 1.5 / 5.6 |
| 1170_SplitWillow_LeafRoom | 030 | 135,990 / 51,078 / 12,740 | 16.7 m, 0.56 | 33.3 m, 0.281 | 1.002 / 0.987 | 0.822 / 0.784 | 3.5 / 4.5 |
| 1173_SevenLayerPaleTree | 030 | 78,254 / 28,934 / 9,558 | 19.3 m, 0.628 | 33.5 m, 0.362 | 1.002 / 0.994 | 0.829 / 0.768 | 0.3 / 2.8 |
| 1179_TwinHangingBirch | 030 | 82,897 / 31,718 / 11,451 | 16.7 m, 0.689 | 27.7 m, 0.416 | 0.999 / 1.0 | 0.787 / 0.72 | 1.0 / 2.9 |
| 1180_LaidFieldHedge_2m | 030 | 70,057 / 26,463 / 8,015 | 15.9 m, 0.239 | 28.9 m, 0.131 | 0.992 / 0.999 | 0.943 / 0.912 | 0.2 / 0.2 |
| 1186_ReedWall_2m | 031 | 14,904 / 5,697 / 2,443 | 11.6 m, 0.282 | 17.7 m, 0.185 | 1.01 / 0.997 | 0.647 / 0.596 | 1.6 / 7.4 |
| 1195_ThornThicket_2m6 | 031 | 46,975 / 17,413 / 4,979 | 5.8 m, 0.492 | 10.8 m, 0.264 | 0.999 / 1.0 | 0.741 / 0.683 | 3.0 / 5.4 |
| 1200_FullMeadow_3m | 031 | 39,947 / 15,132 / 2,835 | 6.4 m, 0.492 | 14.9 m, 0.211 | 0.99 / 1.0 | 0.771 / 0.682 | 1.8 / 10.0 |
| 1662_HalfCrownOak_StubSide | 052 | 141,575 / 52,353 / 15,978 | 21.8 m, 0.509 | 39.5 m, 0.281 | 1.013 / 0.999 | 0.918 / 0.887 | 1.2 / 4.4 |
| 2161_BankOak_WaterArm | 052 | 103,991 / 38,497 / 12,255 | 18.5 m, 0.494 | 32.7 m, 0.28 | 1.01 / 1.0 | 0.925 / 0.893 | 0.8 / 3.4 |
| 0165_Cypress_SlimColumn | 077 | 189,321 / 72,312 / 22,937 | 10.0 m, 0.906 | 17.7 m, 0.512 | 0.99 / 1.001 | 0.939 / 0.908 | 1.3 / 4.3 |
| 0197_Wisteria_Run2m | 077 | 72,528 / 27,665 / 5,609 | 4.2 m, 0.534 | 9.3 m, 0.241 | 0.993 / 0.994 | 0.825 / 0.757 | 0.3 / 1.8 |
| 1181_GreenTurf_Plain | 079 | 52,620 / 20,035 / 5,484 | 4.0 m, 0.7 | 7.6 m, 0.368 | 0.999 / 0.998 | 0.895 / 0.86 | 0.6 / 2.2 |
| 1181_GreenTurf_Daisies | 079 | 55,864 / 21,273 / 5,819 | 4.0 m, 0.697 | 7.3 m, 0.382 | 0.991 / 1.002 | 0.879 / 0.828 | 0.7 / 2.9 |
| 1194_FlowerVerge_2m | 079 | 52,309 / 20,096 / 4,735 | 4.1 m, 0.614 | 8.4 m, 0.3 | 0.988 / 0.994 | 0.784 / 0.655 | 0.4 / 2.6 |
| 1200_GreenMeadow_WhiteUmbels | 079 | 87,662 / 33,288 / 7,194 | 4.2 m, 0.784 | 9.1 m, 0.362 | 0.995 / 0.995 | 0.801 / 0.713 | 0.4 / 3.0 |
| 1200_GreenMeadow_VioletSpikes | 079 | 66,733 / 25,885 / 6,054 | 4.4 m, 0.721 | 9.2 m, 0.345 | 0.993 / 0.999 | 0.825 / 0.736 | 0.4 / 3.3 |
| 1207_ChardRow_FullGrown2m | 079 | 20,634 / 8,571 / 1,759 | 8.0 m, 0.272 | 17.7 m, 0.123 | 0.995 / 1.004 | 0.846 / 0.795 | 1.4 / 2.8 |
| 0194_Lavender_MoundFullBloom | 080 | 51,216 / 19,394 / 4,650 | 4.0 m, 0.315 | 8.1 m, 0.156 | 1.0 / 1.001 | 0.836 / 0.786 | 5.5 / 11.6 |
| 1702_LavenderHedge_FullBloom2m | 080 | 138,028 / 52,334 / 12,422 | 4.0 m, 0.647 | 8.1 m, 0.32 | 0.999 / 1.005 | 0.869 / 0.836 | 5.7 / 12.0 |
| 1162_FarTrees_LeafyGroup | 080 | 76,001 / 28,257 / 8,703 | 89.5 m, 0.271 | 161.3 m, 0.151 | 1.015 / 1.002 | 0.944 / 0.923 | 1.1 / 0.8 |
<!-- /TABLE -->

## 3. Attach them in Unreal
**By script** (sandbox project first): import the 82 meshes with `tools/N_unreal_staging` as usual, then run `attach_lods.py`. It is a dry run until you add `--apply` and the name of the project, works only below `/Game/_Staging/`, leaves meshes with Nanite or with existing levels alone and deletes nothing. **It has never run in Unreal**; `test_attach_lods.py` only checks its logic against a stand-in. If a function has another name in 5.9, it stops before it changes anything.

**By hand:** open the plant of level 0, *Details > LOD Import*, choose LOD 1, pick the FBX, the same for LOD 2. Switch off *Auto Compute LOD Distances* and enter the screen sizes of the table. The third level can end with a cull distance on the foliage type; `tools/O_lod_audit` has a suggestion per plant.

The distances follow one rule: a level starts where a visible triangle of it would cover 4 pixels on a screen 1080 pixels high with 90 degrees field of view. That is early. If you see the change, halve the screen sizes of that plant.

## 4. What it saves in the layouts
<!-- SAVING -->
The twelve layouts of the concept pictures (Batch_079 and Batch_080) together: **201.7 million triangles become 65.1 million (68 % less)** when every plant takes the level that belongs to its distance from the first camera. This is arithmetic with the placed pieces, not a measurement in the engine.

| Layout | Before (million) | After | Saved |
|---|---|---|---|
| gorge | 69.47 | 16.75 | 76 % |
| river | 39.25 | 8.70 | 78 % |
| airfield | 21.45 | 4.46 | 79 % |
| farm | 17.95 | 5.14 | 71 % |
| spring | 14.97 | 4.42 | 70 % |
| kitchen | 11.45 | 6.72 | 41 % |
| garden | 8.27 | 4.11 | 50 % |
| market | 6.62 | 3.03 | 54 % |
| engine | 4.65 | 4.49 | 3 % |
| street | 3.25 | 3.05 | 6 % |
| harbour | 3.15 | 3.04 | 4 % |
| pumphall | 1.19 | 1.19 | 0 % |

Without plants (street, harbour, engine, pump hall) there is nothing to gain here. All numbers: `validation/layout_saving.csv`.
<!-- /SAVING -->
