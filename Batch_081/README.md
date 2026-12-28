# Batch_081 - Lighter levels of detail for the plants that are placed most

**These are no new designs and no new catalogue rows.** Each mesh is a lighter version of a plant you already have: 41 plants, two levels each, 82 meshes. In the twelve layouts of the concept pictures ten plants make up about 69 % of all triangles; this batch takes care of these ten and of the other trees, hedges and flower beds that stand in groups.

* **LOD 1** has about 37 % of the triangles, **LOD 2** about 11 %.
* Names: `ORRA-0162_MatureBroadOak_LOD1.fbx` belongs to `ORRA-0162_MatureBroadOak` of Batch_007. `lod_plan.json` lists every pair with its batch, distance and screen size.
* Pivot, scale, order and names of the material slots, UVs, vertex colours and wind data (second UV set) are the ones of level 0. **No new materials.** The textures in this folder are the same files as in the source batches; do not import them twice.
* No collision: the engine takes it from level 0.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Second edition, 2026-12-28: please replace the first one
The first edition of this batch had a fault: my tool misread the vertex colours, so wetness, moss and grime were far too weak on all 82 meshes. At the change of level a mossy trunk would have turned clean. All 82 meshes were made again. Names, pivots and material slots are the same, so the files can simply be exchanged. **17 of the 82 switch distances changed**, most of them by less than 4 %; the largest change is LOD 2 of `1195_ThornThicket_2m6`, from 10.8 m to 9.8 m. `attach_lods.py` reads the new values from `lod_plan.json`; run it again, or enter them by hand. Stones, burls and short roots now also stay at LOD 2; before, small ones were left out. `validation/levels_report.json` compares every file with level 0.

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
| 0161_WindShapedOak | 007 | 80,320 / 30,311 / 9,787 | 17.0 m, 0.395 | 30.0 m, 0.224 | 1.012 / 1.0 | 0.932 / 0.9 | 1.5 / 4.2 |
| 0162_MatureBroadOak | 007 | 174,722 / 64,909 / 21,055 | 26.0 m, 0.462 | 45.6 m, 0.264 | 1.011 / 1.015 | 0.906 / 0.873 | 1.4 / 3.9 |
| 0164_TwistedSaltPine | 007 | 65,811 / 24,838 / 7,817 | 14.8 m, 0.423 | 26.3 m, 0.238 | 1.006 / 1.0 | 0.952 / 0.909 | 0.5 / 1.4 |
| 0165_TallNarrowSpruce | 007 | 132,733 / 49,796 / 15,737 | 12.5 m, 0.861 | 22.3 m, 0.483 | 1.006 / 0.996 | 0.876 / 0.847 | 0.2 / 2.3 |
| 0166_OrchardTree | 007 | 60,145 / 22,900 / 6,951 | 13.8 m, 0.317 | 25.1 m, 0.174 | 1.01 / 1.003 | 0.878 / 0.832 | 1.6 / 4.7 |
| 0167_PollardStreetTree | 007 | 34,180 / 12,702 / 4,110 | 20.0 m, 0.29 | 35.1 m, 0.165 | 1.015 / 0.999 | 0.924 / 0.888 | 1.4 / 4.7 |
| 0168_LowSpreadingTree | 007 | 109,269 / 41,489 / 13,611 | 19.8 m, 0.43 | 34.6 m, 0.246 | 1.012 / 1.0 | 0.931 / 0.904 | 1.6 / 5.3 |
| 0170_LeaningWillow | 007 | 74,298 / 27,987 / 7,958 | 14.0 m, 0.587 | 26.3 m, 0.312 | 1.002 / 1.01 | 0.789 / 0.74 | 3.4 / 4.6 |
| 0171_WetlandShrub | 007 | 18,776 / 6,932 / 2,006 | 10.8 m, 0.267 | 20.0 m, 0.144 | 0.993 / 0.986 | 0.82 / 0.772 | 1.7 / 2.3 |
| 0173_PaleShadeTree | 007 | 63,029 / 22,778 / 4,379 | 12.3 m, 0.618 | 28.0 m, 0.272 | 1.005 / 0.988 | 0.799 / 0.737 | 0.3 / 6.1 |
| 0174_SunwardTree | 007 | 97,167 / 36,617 / 11,786 | 19.8 m, 0.424 | 34.9 m, 0.241 | 1.0 / 0.999 | 0.912 / 0.873 | 2.4 / 5.8 |
| 0179_ThinBirch | 007 | 29,737 / 11,341 / 4,020 | 13.6 m, 0.562 | 22.8 m, 0.335 | 1.011 / 0.999 | 0.762 / 0.679 | 1.0 / 4.2 |
| 0180_WindbreakHedge_2m | 007 | 49,746 / 18,729 / 6,198 | 12.5 m, 0.209 | 21.7 m, 0.12 | 0.987 / 0.997 | 0.944 / 0.911 | 1.1 / 1.9 |
| 0661_LowWindOak | 030 | 30,828 / 11,536 / 3,901 | 13.4 m, 0.231 | 23.0 m, 0.135 | 0.997 / 1.014 | 0.904 / 0.863 | 2.3 / 4.3 |
| 0662_SlimYoungOak | 030 | 50,599 / 19,223 / 6,218 | 21.0 m, 0.289 | 37.0 m, 0.164 | 1.0 / 0.999 | 0.911 / 0.874 | 2.2 / 5.3 |
| 0679_ThreeStemBirch | 030 | 29,532 / 11,539 / 3,853 | 11.5 m, 0.46 | 19.9 m, 0.266 | 1.013 / 1.0 | 0.788 / 0.716 | 1.1 / 2.6 |
| 1161_LyingCoastOak | 030 | 122,607 / 46,056 / 14,648 | 18.8 m, 0.539 | 33.3 m, 0.304 | 1.015 / 1.0 | 0.922 / 0.891 | 1.0 / 4.1 |
| 1162_HollowGiantOak | 030 | 202,791 / 75,026 / 23,656 | 29.1 m, 0.479 | 51.7 m, 0.269 | 1.012 / 1.0 | 0.919 / 0.892 | 0.9 / 3.9 |
| 1164_RockPine_EightPads | 030 | 101,620 / 37,844 / 11,783 | 18.8 m, 0.614 | 33.8 m, 0.341 | 1.008 / 1.002 | 0.947 / 0.909 | 0.5 / 1.3 |
| 1165_RidgeSpruce_TwoTops | 030 | 110,962 / 41,172 / 12,510 | 19.0 m, 0.766 | 34.5 m, 0.422 | 1.0 / 0.989 | 0.855 / 0.818 | 0.4 / 1.8 |
| 1168_MeetingTree_FlatRoof | 030 | 148,618 / 55,623 / 18,344 | 24.6 m, 0.513 | 42.9 m, 0.294 | 1.012 / 1.0 | 0.947 / 0.925 | 1.4 / 5.4 |
| 1170_SplitWillow_LeafRoom | 030 | 135,990 / 51,078 / 12,749 | 16.7 m, 0.56 | 33.3 m, 0.281 | 1.002 / 0.987 | 0.822 / 0.784 | 3.4 / 4.3 |
| 1173_SevenLayerPaleTree | 030 | 78,254 / 28,936 / 9,779 | 19.3 m, 0.628 | 33.2 m, 0.365 | 1.002 / 0.995 | 0.829 / 0.766 | 0.3 / 3.4 |
| 1179_TwinHangingBirch | 030 | 82,897 / 31,708 / 11,538 | 16.7 m, 0.689 | 27.6 m, 0.417 | 0.999 / 1.0 | 0.787 / 0.72 | 1.1 / 2.8 |
| 1180_LaidFieldHedge_2m | 030 | 70,057 / 26,463 / 8,015 | 15.9 m, 0.239 | 28.9 m, 0.131 | 0.992 / 0.999 | 0.943 / 0.912 | 0.2 / 0.1 |
| 1186_ReedWall_2m | 031 | 14,904 / 5,697 / 2,443 | 11.6 m, 0.282 | 17.7 m, 0.185 | 1.01 / 0.997 | 0.647 / 0.596 | 1.6 / 7.0 |
| 1195_ThornThicket_2m6 | 031 | 46,975 / 18,283 / 6,031 | 5.6 m, 0.51 | 9.8 m, 0.291 | 1.0 / 1.008 | 0.756 / 0.692 | 2.5 / 4.6 |
| 1200_FullMeadow_3m | 031 | 39,947 / 15,132 / 3,127 | 6.4 m, 0.492 | 14.2 m, 0.222 | 0.99 / 0.998 | 0.771 / 0.688 | 1.7 / 8.8 |
| 1662_HalfCrownOak_StubSide | 052 | 141,575 / 52,420 / 16,044 | 21.8 m, 0.509 | 39.4 m, 0.282 | 1.013 / 1.0 | 0.918 / 0.889 | 1.1 / 4.2 |
| 2161_BankOak_WaterArm | 052 | 103,991 / 38,498 / 12,223 | 18.5 m, 0.494 | 32.8 m, 0.279 | 1.01 / 1.0 | 0.925 / 0.893 | 0.8 / 3.3 |
| 0165_Cypress_SlimColumn | 077 | 189,321 / 72,312 / 22,937 | 10.0 m, 0.906 | 17.7 m, 0.512 | 0.99 / 1.001 | 0.939 / 0.908 | 1.3 / 4.3 |
| 0197_Wisteria_Run2m | 077 | 72,528 / 27,665 / 5,717 | 4.2 m, 0.534 | 9.2 m, 0.244 | 0.993 / 1.003 | 0.825 / 0.751 | 0.3 / 1.3 |
| 1181_GreenTurf_Plain | 079 | 52,620 / 20,035 / 5,484 | 4.0 m, 0.7 | 7.6 m, 0.368 | 0.999 / 0.998 | 0.895 / 0.86 | 0.5 / 2.2 |
| 1181_GreenTurf_Daisies | 079 | 55,864 / 21,273 / 5,819 | 4.0 m, 0.697 | 7.3 m, 0.382 | 0.991 / 1.002 | 0.879 / 0.828 | 0.7 / 2.9 |
| 1194_FlowerVerge_2m | 079 | 52,309 / 20,294 / 5,064 | 4.0 m, 0.629 | 8.1 m, 0.311 | 0.992 / 0.994 | 0.797 / 0.671 | 0.5 / 2.7 |
| 1200_GreenMeadow_WhiteUmbels | 079 | 87,662 / 33,288 / 7,194 | 4.2 m, 0.784 | 9.1 m, 0.362 | 0.995 / 0.995 | 0.801 / 0.713 | 0.4 / 2.9 |
| 1200_GreenMeadow_VioletSpikes | 079 | 66,733 / 25,885 / 6,070 | 4.4 m, 0.721 | 9.2 m, 0.345 | 0.993 / 1.0 | 0.825 / 0.735 | 0.4 / 3.2 |
| 1207_ChardRow_FullGrown2m | 079 | 20,634 / 8,571 / 1,759 | 8.0 m, 0.272 | 17.7 m, 0.123 | 0.995 / 1.004 | 0.846 / 0.795 | 1.5 / 3.1 |
| 0194_Lavender_MoundFullBloom | 080 | 51,216 / 19,501 / 4,717 | 4.0 m, 0.315 | 8.1 m, 0.156 | 1.001 / 1.0 | 0.84 / 0.786 | 5.1 / 11.4 |
| 1702_LavenderHedge_FullBloom2m | 080 | 138,028 / 52,615 / 12,736 | 4.0 m, 0.647 | 8.0 m, 0.324 | 1.0 / 0.998 | 0.876 / 0.842 | 4.9 / 11.5 |
| 1162_FarTrees_LeafyGroup | 080 | 76,001 / 28,257 / 8,703 | 89.5 m, 0.271 | 161.3 m, 0.151 | 1.015 / 1.002 | 0.944 / 0.923 | 1.0 / 0.9 |
<!-- /TABLE -->

## 3. Attach them in Unreal
**By script** (sandbox project first): import the 82 meshes with `tools/N_unreal_staging` as usual, then run `attach_lods.py`. It is a dry run until you add `--apply` and the name of the project, works only below `/Game/_Staging/`, leaves meshes with Nanite or with existing levels alone and deletes nothing. **It has never run in Unreal**; `test_attach_lods.py` only checks its logic against a stand-in. If a function has another name in 5.9, it stops before it changes anything.

**By hand:** open the plant of level 0, *Details > LOD Import*, choose LOD 1, pick the FBX, the same for LOD 2. Switch off *Auto Compute LOD Distances* and enter the screen sizes of the table. The third level can end with a cull distance on the foliage type; `tools/O_lod_audit` has a suggestion per plant.

The distances follow one rule: a level starts where a visible triangle of it would cover 4 pixels on a screen 1080 pixels high with 90 degrees field of view. That is early. If you see the change, halve the screen sizes of that plant.

## 4. What it saves in the layouts
<!-- SAVING -->
The twelve layouts of the concept pictures (Batch_079 and Batch_080) together: **201.7 million triangles become 65.6 million (67 % less)** when every plant takes the level that belongs to its distance from the first camera. This is arithmetic with the placed pieces, not a measurement in the engine.

| Layout | Before (million) | After | Saved |
|---|---|---|---|
| gorge | 69.47 | 17.25 | 75 % |
| river | 39.25 | 8.7 | 78 % |
| airfield | 21.45 | 4.46 | 79 % |
| farm | 17.95 | 5.15 | 71 % |
| spring | 14.97 | 4.4 | 71 % |
| kitchen | 11.45 | 6.76 | 41 % |
| garden | 8.27 | 4.1 | 50 % |
| market | 6.62 | 3.03 | 54 % |
| engine | 4.65 | 4.47 | 4 % |
| street | 3.25 | 3.05 | 6 % |
| harbour | 3.15 | 3.04 | 4 % |
| pumphall | 1.19 | 1.19 | 0 % |

Without plants (street, harbour, engine, pump hall) there is nothing to gain here. All numbers: `validation/layout_saving.csv`.
<!-- /SAVING -->

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0161_WindShapedOak_LOD1 | companion | 6.31 x 4.63 x 4.38 | one-off | 30,311 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0161_WindShapedOak_LOD2 | companion | 6.27 x 4.72 x 4.43 | one-off | 9,787 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0162_MatureBroadOak_LOD1 | companion | 12.49 x 12.21 x 11.54 | one-off | 64,909 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0162_MatureBroadOak_LOD2 | companion | 12.43 x 12.28 x 11.5 | one-off | 21,055 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0164_TwistedSaltPine_LOD1 | companion | 5.25 x 4.51 x 6.23 | one-off | 24,838 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0164_TwistedSaltPine_LOD2 | companion | 5.26 x 4.64 x 6.25 | one-off | 7,817 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0165_TallNarrowSpruce_LOD1 | companion | 3.2 x 3.28 x 12.07 | one-off | 49,796 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0165_TallNarrowSpruce_LOD2 | companion | 3.18 x 3.31 x 12 | one-off | 15,737 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0166_OrchardTree_LOD1 | companion | 4.06 x 4.14 x 4.38 | one-off | 22,900 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0166_OrchardTree_LOD2 | companion | 4.06 x 4.06 x 4.4 | one-off | 6,951 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0167_PollardStreetTree_LOD1 | companion | 4.12 x 4.35 x 5.53 | one-off | 12,702 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0167_PollardStreetTree_LOD2 | companion | 4.09 x 4.28 x 5.52 | one-off | 4,110 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0168_LowSpreadingTree_LOD1 | companion | 9.35 x 8.41 x 4.77 | one-off | 41,489 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0168_LowSpreadingTree_LOD2 | companion | 9.46 x 8.4 x 4.83 | one-off | 13,611 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0170_LeaningWillow_LOD1 | companion | 6.39 x 5.94 x 7.01 | one-off | 27,987 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0170_LeaningWillow_LOD2 | companion | 6.41 x 6.12 x 7.18 | one-off | 7,958 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0171_WetlandShrub_LOD1 | companion | 2.13 x 2.34 x 2.25 | one-off | 6,932 | 0 | centre of the root stool at ground level |
| ORRA-0171_WetlandShrub_LOD2 | companion | 2.18 x 2.35 x 2.25 | one-off | 2,006 | 0 | centre of the root stool at ground level |
| ORRA-0173_PaleShadeTree_LOD1 | companion | 4.32 x 4.25 x 8.5 | one-off | 22,778 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0173_PaleShadeTree_LOD2 | companion | 4.38 x 4.37 x 8.52 | one-off | 4,379 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0174_SunwardTree_LOD1 | companion | 6.36 x 5.63 x 7.51 | one-off | 36,617 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0174_SunwardTree_LOD2 | companion | 6.34 x 5.56 x 7.44 | one-off | 11,786 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0179_ThinBirch_LOD1 | companion | 2.96 x 3.02 x 8.61 | one-off | 11,341 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0179_ThinBirch_LOD2 | companion | 3.04 x 2.95 x 8.63 | one-off | 4,020 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0180_WindbreakHedge_2m_LOD1 | companion | 2.26 x 1.24 x 2.07 | one-off | 18,729 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-0180_WindbreakHedge_2m_LOD2 | companion | 2.32 x 1.29 x 2.09 | one-off | 6,198 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-0661_LowWindOak_LOD1 | companion | 3.02 x 2.31 x 1.95 | one-off | 11,536 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0661_LowWindOak_LOD2 | companion | 3 x 2.37 x 1.96 | one-off | 3,901 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0662_SlimYoungOak_LOD1 | companion | 3.64 x 3.55 x 6.81 | one-off | 19,223 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0662_SlimYoungOak_LOD2 | companion | 3.63 x 3.52 x 6.79 | one-off | 6,218 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0679_ThreeStemBirch_LOD1 | companion | 2.64 x 2.5 x 5.66 | one-off | 11,539 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0679_ThreeStemBirch_LOD2 | companion | 2.62 x 2.58 x 5.61 | one-off | 3,853 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1161_LyingCoastOak_LOD1 | companion | 9.85 x 8.43 x 6.19 | one-off | 46,056 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1161_LyingCoastOak_LOD2 | companion | 9.86 x 8.39 x 6.07 | one-off | 14,648 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1162_HollowGiantOak_LOD1 | companion | 15.44 x 14.28 x 12.06 | one-off | 75,026 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1162_HollowGiantOak_LOD2 | companion | 15.36 x 14.29 x 11.86 | one-off | 23,656 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1164_RockPine_EightPads_LOD1 | companion | 10.81 x 7.69 x 10.92 | one-off | 37,844 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1164_RockPine_EightPads_LOD2 | companion | 10.75 x 7.78 x 10.82 | one-off | 11,783 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1165_RidgeSpruce_TwoTops_LOD1 | companion | 6.05 x 5.76 x 16.29 | one-off | 41,172 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1165_RidgeSpruce_TwoTops_LOD2 | companion | 6.09 x 5.73 x 16.33 | one-off | 12,510 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1168_MeetingTree_FlatRoof_LOD1 | companion | 13.97 x 12.66 x 5.2 | one-off | 55,623 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1168_MeetingTree_FlatRoof_LOD2 | companion | 13.86 x 12.64 x 5.29 | one-off | 18,344 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1170_SplitWillow_LeafRoom_LOD1 | companion | 8.73 x 8.35 x 8.1 | one-off | 51,078 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1170_SplitWillow_LeafRoom_LOD2 | companion | 8.61 x 8.12 x 7.9 | one-off | 12,749 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1173_SevenLayerPaleTree_LOD1 | companion | 8.17 x 8.66 x 13.54 | one-off | 28,936 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1173_SevenLayerPaleTree_LOD2 | companion | 8.33 x 8.7 x 13.6 | one-off | 9,779 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1179_TwinHangingBirch_LOD1 | companion | 6.8 x 5.44 x 12.82 | one-off | 31,708 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1179_TwinHangingBirch_LOD2 | companion | 6.81 x 5.39 x 12.85 | one-off | 11,538 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1180_LaidFieldHedge_2m_LOD1 | companion | 2.4 x 2.16 x 3.84 | one-off | 26,463 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-1180_LaidFieldHedge_2m_LOD2 | companion | 2.52 x 2.22 x 3.95 | one-off | 8,015 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-1186_ReedWall_2m_LOD1 | companion | 2.51 x 1.42 x 3.08 | one-off | 5,697 | 0 | start of the 2 m module at the waterline, middle of its depth; stems go 0.3 m below it |
| ORRA-1186_ReedWall_2m_LOD2 | companion | 2.66 x 1.66 x 3.09 | one-off | 2,443 | 0 | start of the 2 m module at the waterline, middle of its depth; stems go 0.3 m below it |
| ORRA-1195_ThornThicket_2m6_LOD1 | companion | 3.03 x 2.15 x 1.66 | one-off | 18,283 | 0 | middle of the thicket at ground level, long side along X |
| ORRA-1195_ThornThicket_2m6_LOD2 | companion | 3.06 x 2.18 x 1.69 | one-off | 6,031 | 0 | middle of the thicket at ground level, long side along X |
| ORRA-1200_FullMeadow_3m_LOD1 | companion | 3.5 x 3.45 x 1.23 | one-off | 15,132 | 0 | centre of the patch at ground level |
| ORRA-1200_FullMeadow_3m_LOD2 | companion | 3.61 x 3.65 x 1.25 | one-off | 3,127 | 0 | centre of the patch at ground level |
| ORRA-1662_HalfCrownOak_StubSide_LOD1 | companion | 8.76 x 7.82 x 9.31 | one-off | 52,420 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1662_HalfCrownOak_StubSide_LOD2 | companion | 8.8 x 7.85 x 9.41 | one-off | 16,044 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2161_BankOak_WaterArm_LOD1 | companion | 4.72 x 9.22 x 7.08 | one-off | 38,498 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2161_BankOak_WaterArm_LOD2 | companion | 4.76 x 9.3 x 6.97 | one-off | 12,223 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0165_Cypress_SlimColumn_LOD1 | companion | 1.91 x 1.87 x 10.16 | one-off | 72,312 | 0 | centre of the stem at ground level (z = 0); the stem goes 0.3 m below ground |
| ORRA-0165_Cypress_SlimColumn_LOD2 | companion | 1.91 x 1.85 x 10.12 | one-off | 22,937 | 0 | centre of the stem at ground level (z = 0); the stem goes 0.3 m below ground |
| ORRA-0197_Wisteria_Run2m_LOD1 | companion | 2.5 x 0.5 x 1.16 | one-off | 27,665 | 0 | start of the run on the wall face (y = 0), on the axis of the stems |
| ORRA-0197_Wisteria_Run2m_LOD2 | companion | 2.57 x 0.62 x 1.16 | one-off | 5,717 | 0 | start of the run on the wall face (y = 0), on the axis of the stems |
| ORRA-1181_GreenTurf_Plain_LOD1 | companion | 3.09 x 3.09 x 0.13 | one-off | 20,035 | 0 | centre of the patch at ground level |
| ORRA-1181_GreenTurf_Plain_LOD2 | companion | 3.09 x 3.04 x 0.22 | one-off | 5,484 | 0 | centre of the patch at ground level |
| ORRA-1181_GreenTurf_Daisies_LOD1 | companion | 3.06 x 3.04 x 0.17 | one-off | 21,273 | 0 | centre of the patch at ground level |
| ORRA-1181_GreenTurf_Daisies_LOD2 | companion | 3.07 x 3.04 x 0.18 | one-off | 5,819 | 0 | centre of the patch at ground level |
| ORRA-1194_FlowerVerge_2m_LOD1 | companion | 2.68 x 1.27 x 1.06 | one-off | 20,294 | 0 | middle of the strip at ground level, long side along X |
| ORRA-1194_FlowerVerge_2m_LOD2 | companion | 2.73 x 1.47 x 1.08 | one-off | 5,064 | 0 | middle of the strip at ground level, long side along X |
| ORRA-1200_GreenMeadow_WhiteUmbels_LOD1 | companion | 3.34 x 3.43 x 1.03 | one-off | 33,288 | 0 | centre of the patch at ground level |
| ORRA-1200_GreenMeadow_WhiteUmbels_LOD2 | companion | 3.23 x 3.58 x 1.04 | one-off | 7,194 | 0 | centre of the patch at ground level |
| ORRA-1200_GreenMeadow_VioletSpikes_LOD1 | companion | 3.28 x 3.31 x 0.59 | one-off | 25,885 | 0 | centre of the patch at ground level |
| ORRA-1200_GreenMeadow_VioletSpikes_LOD2 | companion | 3.51 x 3.54 x 0.69 | one-off | 6,070 | 0 | centre of the patch at ground level |
| ORRA-1207_ChardRow_FullGrown2m_LOD1 | companion | 2.42 x 0.94 x 0.7 | one-off | 8,571 | 0 | start of the row at ground level, row along +X; the next row piece follows at x = 2.0 |
| ORRA-1207_ChardRow_FullGrown2m_LOD2 | companion | 2.33 x 1.07 x 0.66 | one-off | 1,759 | 0 | start of the row at ground level, row along +X; the next row piece follows at x = 2.0 |
| ORRA-0194_Lavender_MoundFullBloom_LOD1 | companion | 1.38 x 1.38 x 0.77 | one-off | 19,501 | 0 | middle of the plant at ground level |
| ORRA-0194_Lavender_MoundFullBloom_LOD2 | companion | 1.39 x 1.39 x 0.77 | one-off | 4,717 | 0 | middle of the plant at ground level |
| ORRA-1702_LavenderHedge_FullBloom2m_LOD1 | companion | 2.87 x 1.37 x 0.8 | one-off | 52,615 | 0 | start of the row on the path side, at ground level (the row runs along +X, 0.9 m deep) |
| ORRA-1702_LavenderHedge_FullBloom2m_LOD2 | companion | 2.86 x 1.39 x 0.8 | one-off | 12,736 | 0 | start of the row on the path side, at ground level (the row runs along +X, 0.9 m deep) |
| ORRA-1162_FarTrees_LeafyGroup_LOD1 | companion | 23.8 x 22.37 x 13.18 | one-off | 28,257 | 0 | middle of the group at ground level |
| ORRA-1162_FarTrees_LeafyGroup_LOD2 | companion | 23.43 x 21.95 x 13.18 | one-off | 8,703 | 0 | middle of the group at ground level |

### Notes per asset

* **ORRA-0161_WindShapedOak_LOD1**: Level of detail 1 of ORRA-0161_WindShapedOak in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0161_WindShapedOak_LOD2**: Level of detail 2 of ORRA-0161_WindShapedOak in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0162_MatureBroadOak_LOD1**: Level of detail 1 of ORRA-0162_MatureBroadOak in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0162_MatureBroadOak_LOD2**: Level of detail 2 of ORRA-0162_MatureBroadOak in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0164_TwistedSaltPine_LOD1**: Level of detail 1 of ORRA-0164_TwistedSaltPine in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0164_TwistedSaltPine_LOD2**: Level of detail 2 of ORRA-0164_TwistedSaltPine in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0165_TallNarrowSpruce_LOD1**: Level of detail 1 of ORRA-0165_TallNarrowSpruce in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0165_TallNarrowSpruce_LOD2**: Level of detail 2 of ORRA-0165_TallNarrowSpruce in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0166_OrchardTree_LOD1**: Level of detail 1 of ORRA-0166_OrchardTree in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0166_OrchardTree_LOD2**: Level of detail 2 of ORRA-0166_OrchardTree in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0167_PollardStreetTree_LOD1**: Level of detail 1 of ORRA-0167_PollardStreetTree in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0167_PollardStreetTree_LOD2**: Level of detail 2 of ORRA-0167_PollardStreetTree in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0168_LowSpreadingTree_LOD1**: Level of detail 1 of ORRA-0168_LowSpreadingTree in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0168_LowSpreadingTree_LOD2**: Level of detail 2 of ORRA-0168_LowSpreadingTree in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0170_LeaningWillow_LOD1**: Level of detail 1 of ORRA-0170_LeaningWillow in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0170_LeaningWillow_LOD2**: Level of detail 2 of ORRA-0170_LeaningWillow in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0171_WetlandShrub_LOD1**: Level of detail 1 of ORRA-0171_WetlandShrub in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0171_WetlandShrub_LOD2**: Level of detail 2 of ORRA-0171_WetlandShrub in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0173_PaleShadeTree_LOD1**: Level of detail 1 of ORRA-0173_PaleShadeTree in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0173_PaleShadeTree_LOD2**: Level of detail 2 of ORRA-0173_PaleShadeTree in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0174_SunwardTree_LOD1**: Level of detail 1 of ORRA-0174_SunwardTree in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0174_SunwardTree_LOD2**: Level of detail 2 of ORRA-0174_SunwardTree in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0179_ThinBirch_LOD1**: Level of detail 1 of ORRA-0179_ThinBirch in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0179_ThinBirch_LOD2**: Level of detail 2 of ORRA-0179_ThinBirch in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0180_WindbreakHedge_2m_LOD1**: Level of detail 1 of ORRA-0180_WindbreakHedge_2m in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0180_WindbreakHedge_2m_LOD2**: Level of detail 2 of ORRA-0180_WindbreakHedge_2m in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0661_LowWindOak_LOD1**: Level of detail 1 of ORRA-0661_LowWindOak in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0661_LowWindOak_LOD2**: Level of detail 2 of ORRA-0661_LowWindOak in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0662_SlimYoungOak_LOD1**: Level of detail 1 of ORRA-0662_SlimYoungOak in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0662_SlimYoungOak_LOD2**: Level of detail 2 of ORRA-0662_SlimYoungOak in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0679_ThreeStemBirch_LOD1**: Level of detail 1 of ORRA-0679_ThreeStemBirch in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0679_ThreeStemBirch_LOD2**: Level of detail 2 of ORRA-0679_ThreeStemBirch in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1161_LyingCoastOak_LOD1**: Level of detail 1 of ORRA-1161_LyingCoastOak in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1161_LyingCoastOak_LOD2**: Level of detail 2 of ORRA-1161_LyingCoastOak in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1162_HollowGiantOak_LOD1**: Level of detail 1 of ORRA-1162_HollowGiantOak in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1162_HollowGiantOak_LOD2**: Level of detail 2 of ORRA-1162_HollowGiantOak in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1164_RockPine_EightPads_LOD1**: Level of detail 1 of ORRA-1164_RockPine_EightPads in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1164_RockPine_EightPads_LOD2**: Level of detail 2 of ORRA-1164_RockPine_EightPads in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1165_RidgeSpruce_TwoTops_LOD1**: Level of detail 1 of ORRA-1165_RidgeSpruce_TwoTops in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1165_RidgeSpruce_TwoTops_LOD2**: Level of detail 2 of ORRA-1165_RidgeSpruce_TwoTops in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1168_MeetingTree_FlatRoof_LOD1**: Level of detail 1 of ORRA-1168_MeetingTree_FlatRoof in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1168_MeetingTree_FlatRoof_LOD2**: Level of detail 2 of ORRA-1168_MeetingTree_FlatRoof in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1170_SplitWillow_LeafRoom_LOD1**: Level of detail 1 of ORRA-1170_SplitWillow_LeafRoom in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1170_SplitWillow_LeafRoom_LOD2**: Level of detail 2 of ORRA-1170_SplitWillow_LeafRoom in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1173_SevenLayerPaleTree_LOD1**: Level of detail 1 of ORRA-1173_SevenLayerPaleTree in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1173_SevenLayerPaleTree_LOD2**: Level of detail 2 of ORRA-1173_SevenLayerPaleTree in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1179_TwinHangingBirch_LOD1**: Level of detail 1 of ORRA-1179_TwinHangingBirch in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1179_TwinHangingBirch_LOD2**: Level of detail 2 of ORRA-1179_TwinHangingBirch in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1180_LaidFieldHedge_2m_LOD1**: Level of detail 1 of ORRA-1180_LaidFieldHedge_2m in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1180_LaidFieldHedge_2m_LOD2**: Level of detail 2 of ORRA-1180_LaidFieldHedge_2m in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1186_ReedWall_2m_LOD1**: Level of detail 1 of ORRA-1186_ReedWall_2m in Batch_031, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1186_ReedWall_2m_LOD2**: Level of detail 2 of ORRA-1186_ReedWall_2m in Batch_031, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1195_ThornThicket_2m6_LOD1**: Level of detail 1 of ORRA-1195_ThornThicket_2m6 in Batch_031, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1195_ThornThicket_2m6_LOD2**: Level of detail 2 of ORRA-1195_ThornThicket_2m6 in Batch_031, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1200_FullMeadow_3m_LOD1**: Level of detail 1 of ORRA-1200_FullMeadow_3m in Batch_031, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1200_FullMeadow_3m_LOD2**: Level of detail 2 of ORRA-1200_FullMeadow_3m in Batch_031, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1662_HalfCrownOak_StubSide_LOD1**: Level of detail 1 of ORRA-1662_HalfCrownOak_StubSide in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1662_HalfCrownOak_StubSide_LOD2**: Level of detail 2 of ORRA-1662_HalfCrownOak_StubSide in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2161_BankOak_WaterArm_LOD1**: Level of detail 1 of ORRA-2161_BankOak_WaterArm in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2161_BankOak_WaterArm_LOD2**: Level of detail 2 of ORRA-2161_BankOak_WaterArm in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0165_Cypress_SlimColumn_LOD1**: Level of detail 1 of ORRA-0165_Cypress_SlimColumn in Batch_077, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0165_Cypress_SlimColumn_LOD2**: Level of detail 2 of ORRA-0165_Cypress_SlimColumn in Batch_077, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0197_Wisteria_Run2m_LOD1**: Level of detail 1 of ORRA-0197_Wisteria_Run2m in Batch_077, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0197_Wisteria_Run2m_LOD2**: Level of detail 2 of ORRA-0197_Wisteria_Run2m in Batch_077, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1181_GreenTurf_Plain_LOD1**: Level of detail 1 of ORRA-1181_GreenTurf_Plain in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1181_GreenTurf_Plain_LOD2**: Level of detail 2 of ORRA-1181_GreenTurf_Plain in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1181_GreenTurf_Daisies_LOD1**: Level of detail 1 of ORRA-1181_GreenTurf_Daisies in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1181_GreenTurf_Daisies_LOD2**: Level of detail 2 of ORRA-1181_GreenTurf_Daisies in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1194_FlowerVerge_2m_LOD1**: Level of detail 1 of ORRA-1194_FlowerVerge_2m in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1194_FlowerVerge_2m_LOD2**: Level of detail 2 of ORRA-1194_FlowerVerge_2m in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1200_GreenMeadow_WhiteUmbels_LOD1**: Level of detail 1 of ORRA-1200_GreenMeadow_WhiteUmbels in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1200_GreenMeadow_WhiteUmbels_LOD2**: Level of detail 2 of ORRA-1200_GreenMeadow_WhiteUmbels in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1200_GreenMeadow_VioletSpikes_LOD1**: Level of detail 1 of ORRA-1200_GreenMeadow_VioletSpikes in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1200_GreenMeadow_VioletSpikes_LOD2**: Level of detail 2 of ORRA-1200_GreenMeadow_VioletSpikes in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1207_ChardRow_FullGrown2m_LOD1**: Level of detail 1 of ORRA-1207_ChardRow_FullGrown2m in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1207_ChardRow_FullGrown2m_LOD2**: Level of detail 2 of ORRA-1207_ChardRow_FullGrown2m in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0194_Lavender_MoundFullBloom_LOD1**: Level of detail 1 of ORRA-0194_Lavender_MoundFullBloom in Batch_080, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0194_Lavender_MoundFullBloom_LOD2**: Level of detail 2 of ORRA-0194_Lavender_MoundFullBloom in Batch_080, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1702_LavenderHedge_FullBloom2m_LOD1**: Level of detail 1 of ORRA-1702_LavenderHedge_FullBloom2m in Batch_080, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1702_LavenderHedge_FullBloom2m_LOD2**: Level of detail 2 of ORRA-1702_LavenderHedge_FullBloom2m in Batch_080, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1162_FarTrees_LeafyGroup_LOD1**: Level of detail 1 of ORRA-1162_FarTrees_LeafyGroup in Batch_080, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1162_FarTrees_LeafyGroup_LOD2**: Level of detail 2 of ORRA-1162_FarTrees_LeafyGroup in Batch_080, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoliageAtlas_LavenderBlue | 1.0 | 2048 px | 1.12 x 1.42 x 2.35, everywhere |
| M_BM_FoliageAtlas_WisteriaLilac | 1.0 | 2048 px | 1.62 x 1.52 x 2.05, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 65 passed clean, 17 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0166_OrchardTree_LOD1: uv_area: 140 of 22900 triangles (0.61%) have no UV area
* ORRA-0170_LeaningWillow_LOD2: normals: 0 zero-length/non-finite, 1.14% of corners oppose their face
* ORRA-0171_WetlandShrub_LOD1: normals: 0 zero-length/non-finite, 2.34% of corners oppose their face
* ORRA-0171_WetlandShrub_LOD2: normals: 0 zero-length/non-finite, 2.68% of corners oppose their face
* ORRA-0173_PaleShadeTree_LOD1: normals: 0 zero-length/non-finite, 1.01% of corners oppose their face
* ORRA-0174_SunwardTree_LOD1: normals: 0 zero-length/non-finite, 1.54% of corners oppose their face
* ORRA-0174_SunwardTree_LOD2: normals: 0 zero-length/non-finite, 1.63% of corners oppose their face
* ORRA-0661_LowWindOak_LOD1: normals: 0 zero-length/non-finite, 1.12% of corners oppose their face
* ORRA-0661_LowWindOak_LOD2: normals: 0 zero-length/non-finite, 1.05% of corners oppose their face
* ORRA-0662_SlimYoungOak_LOD1: normals: 0 zero-length/non-finite, 1.27% of corners oppose their face
* ORRA-1170_SplitWillow_LeafRoom_LOD2: normals: 0 zero-length/non-finite, 1.72% of corners oppose their face
* ORRA-1195_ThornThicket_2m6_LOD1: normals: 0 zero-length/non-finite, 1.02% of corners oppose their face
* ORRA-1195_ThornThicket_2m6_LOD2: normals: 0 zero-length/non-finite, 1.35% of corners oppose their face
* ORRA-2161_BankOak_WaterArm_LOD1: normals: 0 zero-length/non-finite, 1.60% of corners oppose their face
* ORRA-2161_BankOak_WaterArm_LOD2: normals: 0 zero-length/non-finite, 1.57% of corners oppose their face
* ORRA-1207_ChardRow_FullGrown2m_LOD1: texel_density: M_BM_EarthPacked: 2.97x the density its 2.0 m tile implies
* ORRA-1207_ChardRow_FullGrown2m_LOD2: texel_density: M_BM_EarthPacked: 2.95x the density its 2.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each mesh alone, close by: **from this distance the enlarged leaves are plain to see, that is expected.** `previews/_compare_<plant>.png` shows level 0, 1 and 2 side by side: above close by, below at the distance where the lighter level takes over.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Vertex colours:** wetness, moss, grime and random value of all 82 meshes agree with level 0 (`tools/leaf_lod/check_levels.py`, result in `validation/levels_report.json`). This test did not exist for the first edition, which is why its fault went out.
* **Files:** every FBX was imported again into an empty scene: 82 files, no failure, 17 with a notice. The notices: on 14 meshes 1 to 3 % of the leaf corners carry a normal that points away from their face; that is the soft leaf shading taken over from level 0. On `0166_OrchardTree_LOD1` 0.6 % of the triangles have no UV area. The earth under `1207_ChardRow` has finer texture than usual, as at level 0.
* **Material slots:** each level has the slots of level 0 in the same order, and none of them is empty.
* **Direction of the faces:** 82 of 82 as meant. A first version had twigs that ended as flat strips, seen from one side only; now every branch stays a tube.
* **Looking in from outside:** 49 of 82 closed. On the other 33 (7 of them LOD 1) you can look into open ends of branches: 0.3 to 5.4 % of the view rays, the most on `0662_SlimYoungOak_LOD2`. At the distances of the table they are a few pixels.
* **Faces in the same plane:** one mesh has leaves that lie on each other: 12 cm2 on `1170_SplitWillow_LeafRoom_LOD1`, 5 to 6 m up.
* **Compared with level 0** at the distance where the level takes over: area covered 0.99 to 1.02 of level 0 at both levels; outlines overlap by 0.65 to 0.95 (LOD 1) and 0.60 to 0.93 (LOD 2); mean colour differs by at most 5.1 and 11.5 of 255, the most on the two lavenders.
* **`attach_lods.py`:** 16 of 16 tests passed against a stand-in for the editor functions (dry run, staging folder only, refuses without a project name, stops when the engine lacks a function). It has never run in Unreal.

## Known weak points

* From close by LOD 2 looks coarse: big leaves, bare twigs. It is made for the distance in the table.
* From below and close by you can look into open branch ends at LOD 2.
* The white flowers of the meadows become sparse at LOD 2, and the reeds lose most of their thin stalks.
* The two hedges have dark boards inside that keep the light out. They stay in every level; from close by they show between the thinned leaves.
* The change from one level to the next is a jump. Dithered LOD transition in the material softens it.
* Leaves that stay are bigger, so their shadows on the ground have fewer and larger spots of light.
* Nobody has measured the gain in the engine. Section 4 is arithmetic on the placed pieces.
* The other 76 trees are in Batch_083. About 125 low plants of the library have no lighter versions; `tools/leaf_lod` can make them in the same way.

## Rebuild
`python calibrate.py` measures the growth again (about half an hour, result `lod_table.json`), `python generator.py --skip-textures --previews` rebuilds the meshes, `python make_plan.py` and `python layout_saving.py` write the tables. All of it needs the whole repository.
