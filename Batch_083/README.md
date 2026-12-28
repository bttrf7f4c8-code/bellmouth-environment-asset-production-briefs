# Batch_083 - Lighter levels of detail for the other trees

**These are no new designs and no new catalogue rows.** Each mesh is a lighter version of a tree you already have: 76 trees, bushes, hedges, stumps and root systems of the group "Trees and woody vegetation", two levels each, 152 meshes. Batch_081 did the same for the 41 plants that stand most often in the layouts. Together they cover every plant of that group that has leaves and more than 20,000 triangles.

* **LOD 1** has about 38 % of the triangles, **LOD 2** about 11 %.
* Names: `ORRA-2162_ButtressOak_FloodLine_LOD1.fbx` belongs to `ORRA-2162_ButtressOak_FloodLine` of Batch_052. `lod_plan.json` lists every pair with its batch, distance and screen size.
* Pivot, scale, order and names of the material slots, UVs, vertex colours and wind data (second UV set) are the ones of level 0. **No new materials.** The textures in this folder are the same files as in the source batches; do not import them twice.
* No collision: the engine takes it from level 0.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## 1. Do you need them?
**Only where Nanite is off for these plants.** Nanite makes its own levels and does not use these meshes. The leaves are cut out as real shapes, no opacity mask is used; whether Nanite or these levels are faster for them on your machines has not been measured, not by me and not here. Try one group of trees both ways and look at the GPU time before you attach all of them.

## 2. How they were made
`tools/leaf_lod` takes whole leaves away, spread evenly over the crown, and enlarges the ones that stay. Stalk, leaves and flower of one shoot go together, so no flower is left hanging in the air. Grass blades and needles get wider first and longer only when that is not enough. Stalks and hanging twigs keep their place and length and only get thicker, fruit grows by half at most, and nothing leaves the outline of the plant by more than 3 %. Trunk and branches are simplified on their own; at LOD 2 thin twigs below 0.5 m are gone. Stones, knee roots, roots that touch the ground, the splinters on broken trunks and the nest on the drowned snag stay at both levels. Sawn ends of trunks and branches, and the dark boards inside the hedges, keep their size. The three clipped hedges keep more leaves than the rest (about 42 and 19 %), so that no bare patch of the board shows.

`calibrate.py` then drew level 0 and the lighter mesh from four sides, in the same light, at the size they have on the screen where the level takes over, and set the growth of the leaves so that both cover the same area. Three numbers per mesh are in `validation/lod_compare.csv`:

| Number | Meaning | Good is |
|---|---|---|
| `cover` | pixels the lighter mesh covers, divided by those of level 0 | 1.00 |
| `shape` | how far the two outlines overlap | 1.00; loose, thin crowns come out lower, because single leaves stand elsewhere |
| `colour_difference` | difference of the mean colour, 0 to 255 | 0 |

<!-- TABLE -->
| Plant | Batch | Triangles 0 / 1 / 2 | LOD 1 from, screen size | LOD 2 from, screen size | cover 1 / 2 | shape 1 / 2 | colour 1 / 2 |
|---|---|---|---|---|---|---|---|
| 0172_DwarfConifer | 007 | 28,827 / 11,058 / 2,762 | 6.6 m, 0.297 | 13.3 m, 0.147 | 0.999 / 1.004 | 0.873 / 0.829 | 0.3 / 1.9 |
| 0664_DunePine_GreenToGround | 030 | 26,067 / 9,947 / 3,203 | 11.7 m, 0.248 | 20.6 m, 0.141 | 1.01 / 0.993 | 0.912 / 0.862 | 0.6 / 2.3 |
| 0665_ConeSpruce_4m | 030 | 42,180 / 15,774 / 4,969 | 10.8 m, 0.358 | 19.2 m, 0.201 | 1.003 / 0.995 | 0.858 / 0.826 | 0.4 / 1.6 |
| 0666_EspalierFruit_FourTiers | 030 | 21,353 / 8,062 / 1,439 | 6.9 m, 0.578 | 16.4 m, 0.243 | 0.996 / 0.997 | 0.725 / 0.641 | 1.8 / 4.1 |
| 0668_ThreeStemUmbrella | 030 | 51,648 / 19,651 / 6,981 | 16.6 m, 0.267 | 27.8 m, 0.159 | 1.008 / 0.999 | 0.928 / 0.89 | 1.5 / 6.5 |
| 0670_UprightWillow | 030 | 27,625 / 10,531 / 2,884 | 11.1 m, 0.34 | 21.2 m, 0.178 | 1.003 / 0.999 | 0.767 / 0.71 | 4.1 / 5.4 |
| 0672_CushionConifer | 030 | 24,541 / 9,996 / 2,143 | 5.1 m, 0.165 | 10.9 m, 0.077 | 0.999 / 0.986 | 0.943 / 0.889 | 0.6 / 3.5 |
| 0673_TwinPaleTree | 030 | 41,982 / 15,721 / 2,980 | 10.0 m, 0.48 | 22.9 m, 0.209 | 0.997 / 0.999 | 0.756 / 0.68 | 0.9 / 5.6 |
| 0674_LightSeeker_SlimTrunk | 030 | 32,953 / 12,804 / 4,050 | 16.7 m, 0.268 | 29.6 m, 0.151 | 0.998 / 0.999 | 0.913 / 0.859 | 2.9 / 5.3 |
| 0680_LowGardenHedge_2m | 030 | 28,340 / 11,805 / 5,539 | 8.8 m, 0.231 | 12.8 m, 0.159 | 1.01 / 1.012 | 0.953 / 0.938 | 1.2 / 2.3 |
| 1163_OpenGrownOak_LowFork | 030 | 67,645 / 26,522 / 4,256 | 7.1 m, 0.621 | 17.8 m, 0.248 | 0.991 / 1.001 | 0.687 / 0.588 | 0.9 / 5.1 |
| 1166_OldFruitTree_TimberProps | 030 | 89,221 / 33,615 / 10,392 | 15.3 m, 0.424 | 27.5 m, 0.236 | 1.01 / 1.009 | 0.888 / 0.845 | 1.1 / 3.3 |
| 1167_GiantKnuckleTree | 030 | 46,554 / 17,083 / 5,198 | 25.0 m, 0.298 | 45.3 m, 0.165 | 1.013 / 1.01 | 0.892 / 0.861 | 1.1 / 3.5 |
| 1169_ForkedDeadGiant | 030 | 23,565 / 8,875 / 2,276 | 24.1 m, 0.423 | 47.5 m, 0.214 | 0.999 / 0.987 | 0.994 / 0.968 | 0.0 / 0.3 |
| 1171_ThicketRing_27Stems | 030 | 73,966 / 27,084 / 8,225 | 12.0 m, 0.416 | 21.7 m, 0.23 | 0.996 / 1.001 | 0.862 / 0.824 | 1.2 / 2.9 |
| 1172_CreepingConifer_DeadArms | 030 | 69,270 / 25,901 / 6,410 | 9.1 m, 0.41 | 18.4 m, 0.203 | 0.997 / 0.989 | 0.916 / 0.887 | 0.3 / 1.8 |
| 1174_ProppedLightSeeker | 030 | 138,646 / 51,786 / 16,322 | 24.6 m, 0.497 | 43.8 m, 0.279 | 1.013 / 0.999 | 0.93 / 0.904 | 1.1 / 4.4 |
| 1176_UprootedGiant | 030 | 33,419 / 11,852 / 2,871 | 25.6 m, 0.411 | 52.0 m, 0.202 | 0.997 / 1.01 | 0.979 / 0.936 | 0.0 / 0.7 |
| 1177_StiltRoots_1m5 | 030 | 30,508 / 10,698 / 3,101 | 20.0 m, 0.43 | 37.2 m, 0.231 | 0.999 / 0.991 | 0.994 / 0.973 | 0.0 / 0.5 |
| 1178_HollowStump_Ferns | 030 | 29,298 / 10,763 / 1,920 | 14.3 m, 0.249 | 34.0 m, 0.105 | 1.0 / 1.004 | 0.996 / 0.97 | 0.2 / 1.5 |
| 1661_WaveOak_PathArch | 052 | 113,207 / 41,995 / 12,973 | 17.3 m, 0.538 | 31.1 m, 0.299 | 1.012 / 1.0 | 0.917 / 0.885 | 1.2 / 4.1 |
| 1664_CreepingPine_6m | 052 | 71,048 / 26,675 / 8,163 | 13.4 m, 0.493 | 24.2 m, 0.273 | 1.005 / 1.001 | 0.965 / 0.939 | 0.4 / 1.7 |
| 1665_FlagSpruce_Skirt | 052 | 62,701 / 23,314 / 6,842 | 14.5 m, 0.61 | 26.9 m, 0.329 | 1.009 / 1.0 | 0.834 / 0.8 | 0.4 / 1.6 |
| 1666_FruitTree_StoneRing | 052 | 104,850 / 38,595 / 11,738 | 13.0 m, 0.39 | 23.7 m, 0.214 | 1.011 / 0.998 | 0.939 / 0.916 | 0.9 / 2.9 |
| 1667_StayedPollard_IronBand | 052 | 31,516 / 11,557 / 3,970 | 18.4 m, 0.334 | 31.4 m, 0.196 | 1.014 / 1.007 | 0.885 / 0.84 | 1.9 / 4.2 |
| 1668_ShornDropTree | 052 | 120,055 / 45,035 / 14,233 | 15.9 m, 0.441 | 28.2 m, 0.249 | 1.013 / 0.998 | 0.931 / 0.906 | 1.3 / 5.2 |
| 1669_CombedSnag_SpiralGrain | 052 | 25,508 / 9,130 / 1,742 | 14.3 m, 0.483 | 32.8 m, 0.21 | 0.995 / 0.98 | 0.991 / 0.96 | 0.0 / 0.2 |
| 1670_StreamingWillow | 052 | 81,475 / 43,614 / 15,533 | 10.9 m, 0.729 | 18.3 m, 0.434 | 0.998 / 1.002 | 0.852 / 0.794 | 2.5 / 4.1 |
| 1671_LaidShrub_ThreeStools | 052 | 33,172 / 12,202 / 3,313 | 10.5 m, 0.469 | 20.1 m, 0.245 | 1.002 / 0.998 | 0.848 / 0.798 | 1.4 / 1.5 |
| 1672_KrummholzMat_4m | 052 | 91,889 / 34,028 / 8,396 | 8.3 m, 0.493 | 16.7 m, 0.245 | 0.998 / 0.992 | 0.939 / 0.916 | 0.5 / 1.6 |
| 1673_ZigzagPaleTree | 052 | 44,872 / 16,599 / 5,673 | 16.0 m, 0.519 | 27.3 m, 0.304 | 1.008 / 0.986 | 0.827 / 0.761 | 0.8 / 4.2 |
| 1674_OneWingTree | 052 | 96,095 / 35,840 / 11,365 | 20.9 m, 0.498 | 37.2 m, 0.28 | 1.003 / 1.0 | 0.945 / 0.92 | 2.1 / 4.5 |
| 1676_SnappedOak_OnStump | 052 | 35,186 / 13,346 / 3,015 | 13.8 m, 0.648 | 29.0 m, 0.308 | 0.994 / 0.953 | 0.988 / 0.937 | 0.1 / 0.1 |
| 1677_CableRoots_Windward | 052 | 22,526 / 7,905 / 2,283 | 16.8 m, 0.503 | 31.2 m, 0.271 | 1.0 / 0.985 | 0.992 / 0.961 | 0.0 / 0.1 |
| 1678_RibbedStump_LeeFerns | 052 | 25,713 / 9,416 / 1,941 | 11.3 m, 0.264 | 25.0 m, 0.119 | 0.999 / 1.005 | 0.989 / 0.964 | 0.2 / 1.0 |
| 1679_BowedBirch_Arch | 052 | 30,907 / 12,084 / 4,717 | 13.9 m, 0.531 | 22.3 m, 0.331 | 1.009 / 0.988 | 0.786 / 0.711 | 0.8 / 2.4 |
| 1680_WedgeHedge_2m | 052 | 63,763 / 26,467 / 12,249 | 12.0 m, 0.274 | 17.7 m, 0.186 | 1.004 / 1.008 | 0.953 / 0.938 | 1.0 / 2.2 |
| 2162_ButtressOak_FloodLine | 052 | 148,995 / 55,157 / 18,146 | 23.4 m, 0.425 | 40.7 m, 0.245 | 1.013 / 0.999 | 0.925 / 0.897 | 0.9 / 4.1 |
| 2164_StiltPine_TideEdge | 052 | 60,904 / 22,726 / 7,079 | 15.4 m, 0.476 | 27.5 m, 0.267 | 1.006 / 1.001 | 0.959 / 0.918 | 0.3 / 1.0 |
| 2165_BogSprucePair | 052 | 49,920 / 18,401 / 5,573 | 13.8 m, 0.53 | 25.0 m, 0.292 | 1.005 / 0.988 | 0.843 / 0.801 | 0.3 / 2.0 |
| 2166_BasinFruitTree_Post | 052 | 70,358 / 26,443 / 7,986 | 13.9 m, 0.365 | 25.3 m, 0.201 | 1.015 / 1.015 | 0.914 / 0.873 | 1.3 / 3.6 |
| 2167_CanalPollard_WallRoots | 052 | 54,691 / 20,186 / 5,573 | 17.4 m, 0.385 | 33.1 m, 0.202 | 1.0 / 1.007 | 0.886 / 0.842 | 2.3 / 5.4 |
| 2168_SkimmingTree | 052 | 115,821 / 43,264 / 13,687 | 16.1 m, 0.386 | 28.7 m, 0.217 | 1.014 / 1.0 | 0.926 / 0.898 | 1.4 / 5.3 |
| 2169_DrownedSnag | 052 | 22,823 / 8,159 / 1,870 | 13.4 m, 0.516 | 28.0 m, 0.247 | 0.996 / 0.982 | 0.992 / 0.967 | 0.1 / 0.5 |
| 2170_LyingWillow_ShootRow | 052 | 36,530 / 13,090 / 3,411 | 14.2 m, 0.577 | 27.8 m, 0.295 | 1.003 / 0.999 | 0.832 / 0.783 | 1.6 / 3.0 |
| 2171_RedRootThicket | 052 | 62,278 / 23,106 / 4,699 | 9.0 m, 0.414 | 19.9 m, 0.187 | 0.997 / 1.0 | 0.803 / 0.7 | 1.9 / 4.9 |
| 2172_HangingConifer_WetRock | 052 | 97,099 / 36,276 / 9,336 | 8.5 m, 0.413 | 16.8 m, 0.209 | 0.997 / 0.987 | 0.9 / 0.871 | 0.3 / 1.9 |
| 2173_KneeRootTree | 052 | 51,163 / 18,916 / 6,828 | 14.6 m, 0.556 | 24.3 m, 0.334 | 1.01 / 0.988 | 0.834 / 0.764 | 0.8 / 4.6 |
| 2174_LevelTrunk_OverWater | 052 | 100,958 / 37,651 / 10,740 | 18.0 m, 0.541 | 33.7 m, 0.289 | 1.014 / 0.998 | 0.953 / 0.93 | 1.0 / 4.0 |
| 2175_DroopingFruitBough | 052 | 26,924 / 9,734 / 1,381 | 6.2 m, 0.33 | 16.6 m, 0.123 | 1.015 / 1.001 | 0.765 / 0.683 | 2.4 / 9.4 |
| 2176_TrunkBridge | 052 | 25,708 / 9,514 / 2,191 | 12.7 m, 0.538 | 26.4 m, 0.259 | 1.0 / 0.994 | 0.993 / 0.975 | 0.1 / 0.4 |
| 2178_DrownedStump_SedgeIsland | 052 | 26,272 / 9,998 / 2,383 | 12.1 m, 0.295 | 24.7 m, 0.145 | 1.001 / 1.011 | 0.955 / 0.919 | 0.4 / 0.7 |
| 2179_HummockBirch | 052 | 38,166 / 15,850 / 5,693 | 11.7 m, 0.383 | 19.6 m, 0.229 | 1.009 / 0.996 | 0.819 / 0.754 | 1.8 / 3.7 |
| 2180_LivingWillowSpiling_2m | 052 | 57,389 / 20,732 / 5,668 | 7.8 m, 0.406 | 15.0 m, 0.211 | 1.002 / 1.001 | 0.87 / 0.831 | 1.0 / 2.9 |
| 2661_SplitCoastOak_OneArm | 052 | 60,752 / 22,197 / 6,030 | 16.0 m, 0.555 | 30.7 m, 0.289 | 1.01 / 1.012 | 0.922 / 0.881 | 0.7 / 1.8 |
| 2662_StagheadOak_CableBrace | 052 | 102,181 / 37,885 / 9,526 | 18.2 m, 0.588 | 36.2 m, 0.296 | 1.008 / 1.0 | 0.957 / 0.923 | 0.3 / 1.4 |
| 2664_LivingStripPine | 052 | 48,170 / 17,636 / 4,118 | 13.1 m, 0.457 | 27.1 m, 0.221 | 0.999 / 1.012 | 0.972 / 0.915 | 0.3 / 1.6 |
| 2665_BrokenTopSpruce | 052 | 69,449 / 25,697 / 6,876 | 12.2 m, 0.642 | 23.5 m, 0.333 | 1.006 / 0.987 | 0.841 / 0.799 | 0.2 / 1.9 |
| 2666_BoltedFruitTree | 052 | 50,615 / 19,224 / 5,542 | 13.3 m, 0.384 | 24.8 m, 0.206 | 1.013 / 1.014 | 0.904 / 0.864 | 1.3 / 3.3 |
| 2667_StoneFilledPollard | 052 | 35,497 / 12,789 / 2,990 | 13.3 m, 0.352 | 27.4 m, 0.171 | 1.012 / 1.014 | 0.899 / 0.857 | 1.1 / 3.1 |
| 2668_LostLimbTree | 052 | 96,478 / 35,650 / 9,989 | 16.3 m, 0.474 | 30.9 m, 0.25 | 1.011 / 1.001 | 0.915 / 0.88 | 1.2 / 3.9 |
| 2669_SnagWithLastShoot | 052 | 34,853 / 12,813 / 3,749 | 15.3 m, 0.389 | 28.2 m, 0.211 | 1.014 / 1.001 | 0.942 / 0.913 | 0.3 / 2.1 |
| 2670_WillowShell | 052 | 87,753 / 31,800 / 8,836 | 13.6 m, 0.449 | 25.7 m, 0.238 | 1.001 / 1.001 | 0.834 / 0.795 | 2.8 / 3.2 |
| 2671_BrokenShrub_NewShoots | 052 | 34,753 / 12,669 / 2,496 | 6.5 m, 0.51 | 14.6 m, 0.227 | 0.986 / 1.001 | 0.854 / 0.758 | 0.7 / 7.8 |
| 2672_HalfBrownConifer | 052 | 40,155 / 15,224 / 3,293 | 8.5 m, 0.372 | 18.2 m, 0.174 | 1.0 / 1.0 | 0.913 / 0.837 | 2.3 / 8.0 |
| 2673_WoundedPaleTree | 052 | 36,206 / 13,486 / 3,789 | 14.0 m, 0.59 | 26.5 m, 0.312 | 1.012 / 0.996 | 0.853 / 0.782 | 0.7 / 2.4 |
| 2674_SecondCrownTree | 052 | 59,754 / 22,173 / 6,042 | 17.5 m, 0.46 | 33.5 m, 0.24 | 1.015 / 1.0 | 0.933 / 0.897 | 0.7 / 2.9 |
| 2676_FallenTree_StillGreen | 052 | 97,922 / 36,116 / 10,829 | 16.9 m, 0.503 | 30.9 m, 0.275 | 1.013 / 0.999 | 0.946 / 0.923 | 0.8 / 3.3 |
| 2677_WornPathRoots | 052 | 22,735 / 7,988 / 2,316 | 13.0 m, 0.449 | 24.1 m, 0.242 | 1.0 / 0.987 | 0.995 / 0.971 | 0.1 / 0.5 |
| 2679_HangingTopBirch | 052 | 51,134 / 19,335 / 5,468 | 11.6 m, 0.524 | 21.8 m, 0.279 | 1.013 / 1.0 | 0.824 / 0.766 | 0.5 / 2.8 |
| 2680_GappyHedge_Wattle_2m | 052 | 97,619 / 39,575 / 17,269 | 11.0 m, 0.293 | 16.7 m, 0.193 | 1.003 / 1.012 | 0.947 / 0.927 | 0.8 / 1.9 |
| 0166_FigTree_OldLeaning | 074 | 100,904 / 38,301 / 6,180 | 13.4 m, 0.406 | 33.3 m, 0.164 | 1.011 / 1.015 | 0.819 / 0.763 | 1.5 / 5.0 |
| 0165_Cypress_OldTwinTop | 077 | 177,532 / 66,387 / 20,935 | 8.8 m, 0.768 | 15.7 m, 0.43 | 0.991 / 0.999 | 0.946 / 0.913 | 0.7 / 3.2 |
| 0175_PlaneBough_TopEdge | 077 | 23,391 / 8,640 / 1,397 | 8.2 m, 0.466 | 20.4 m, 0.187 | 1.0 / 0.996 | 0.749 / 0.645 | 2.6 / 5.2 |
| 0175_PearBough_FromTheStem | 079 | 26,960 / 9,957 / 1,751 | 5.3 m, 0.512 | 12.6 m, 0.215 | 1.015 / 1.0 | 0.769 / 0.709 | 1.3 / 4.0 |
| 1162_FarTrees_LeafySlope60m | 080 | 105,065 / 38,627 / 11,745 | 109.5 m, 0.58 | 198.7 m, 0.32 | 0.998 / 1.0 | 0.913 / 0.88 | 0.2 / 2.8 |
<!-- /TABLE -->

## 3. Attach them in Unreal
**By script** (sandbox project first): import the 152 meshes with `tools/N_unreal_staging` as usual, then run `attach_lods.py`. It is a dry run until you add `--apply` and the name of the project, works only below `/Game/_Staging/`, leaves meshes with Nanite or with existing levels alone and deletes nothing. **It has never run in Unreal**; `test_attach_lods.py` only checks its logic against a stand-in. If a function has another name in 5.9, it stops before it changes anything.

**By hand:** open the plant of level 0, *Details > LOD Import*, choose LOD 1, pick the FBX, the same for LOD 2. Switch off *Auto Compute LOD Distances* and enter the screen sizes of the table. The third level can end with a cull distance on the foliage type; `tools/O_lod_audit` has a suggestion per plant.

The distances follow one rule: a level starts where a visible triangle of it would cover 4 pixels on a screen 1080 pixels high with 90 degrees field of view. That is early. If you see the change, halve the screen sizes of that plant.

## 4. What it saves
All 76 trees once each: **4.49 million triangles at level 0, 1.69 million at LOD 1, 0.49 million at LOD 2.** In the finished layouts these trees are rare (the river layout has seven of one kind), so the numbers there hardly change; the gain comes when you plant your own woods with them. This is arithmetic, not a measurement in the engine.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0172_DwarfConifer_LOD1 | companion | 1.9 x 1.78 x 1.39 | one-off | 11,058 | 0 | centre of the root stool at ground level |
| ORRA-0172_DwarfConifer_LOD2 | companion | 1.91 x 1.78 x 1.39 | one-off | 2,762 | 0 | centre of the root stool at ground level |
| ORRA-0664_DunePine_GreenToGround_LOD1 | companion | 2.09 x 1.79 x 3.2 | one-off | 9,947 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0664_DunePine_GreenToGround_LOD2 | companion | 2.13 x 1.88 x 3.21 | one-off | 3,203 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0665_ConeSpruce_4m_LOD1 | companion | 2.08 x 2.13 x 4.26 | one-off | 15,774 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0665_ConeSpruce_4m_LOD2 | companion | 2.11 x 2.14 x 4.29 | one-off | 4,969 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0666_EspalierFruit_FourTiers_LOD1 | companion | 4.06 x 0.51 x 2.65 | one-off | 8,062 | 0 | foot of the stem at ground level; the frame runs along X, fruit side is -Y |
| ORRA-0666_EspalierFruit_FourTiers_LOD2 | companion | 4.06 x 0.5 x 2.64 | one-off | 1,439 | 0 | foot of the stem at ground level; the frame runs along X, fruit side is -Y |
| ORRA-0668_ThreeStemUmbrella_LOD1 | companion | 4.71 x 4.46 x 3.14 | one-off | 19,651 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0668_ThreeStemUmbrella_LOD2 | companion | 4.67 x 4.52 x 3.18 | one-off | 6,981 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0670_UprightWillow_LOD1 | companion | 2.86 x 2.35 x 4.07 | one-off | 10,531 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0670_UprightWillow_LOD2 | companion | 2.8 x 2.55 x 4.06 | one-off | 2,884 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0672_CushionConifer_LOD1 | companion | 0.9 x 0.81 x 0.65 | one-off | 9,996 | 0 | centre of the plant at ground level |
| ORRA-0672_CushionConifer_LOD2 | companion | 0.9 x 0.82 x 0.65 | one-off | 2,143 | 0 | centre of the plant at ground level |
| ORRA-0673_TwinPaleTree_LOD1 | companion | 2.95 x 2.67 x 5.3 | one-off | 15,721 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0673_TwinPaleTree_LOD2 | companion | 2.82 x 2.73 x 5.34 | one-off | 2,980 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0674_LightSeeker_SlimTrunk_LOD1 | companion | 3.02 x 2.48 x 4.21 | one-off | 12,804 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0674_LightSeeker_SlimTrunk_LOD2 | companion | 2.98 x 2.55 x 4.24 | one-off | 4,050 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0680_LowGardenHedge_2m_LOD1 | companion | 2.15 x 0.68 x 1.04 | one-off | 11,805 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-0680_LowGardenHedge_2m_LOD2 | companion | 2.18 x 0.71 x 1.06 | one-off | 5,539 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-1163_OpenGrownOak_LowFork_LOD1 | companion | 3.49 x 3.01 x 4.62 | one-off | 26,522 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1163_OpenGrownOak_LowFork_LOD2 | companion | 3.63 x 2.99 x 4.71 | one-off | 4,256 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1166_OldFruitTree_TimberProps_LOD1 | companion | 6.61 x 6.07 x 5.05 | one-off | 33,615 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1166_OldFruitTree_TimberProps_LOD2 | companion | 6.65 x 5.98 x 5.11 | one-off | 10,392 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1167_GiantKnuckleTree_LOD1 | companion | 7.25 x 6.47 x 7.26 | one-off | 17,083 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1167_GiantKnuckleTree_LOD2 | companion | 7.23 x 6.48 x 7.27 | one-off | 5,198 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1169_ForkedDeadGiant_LOD1 | companion | 6.54 x 4.65 x 9.73 | one-off | 8,875 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1169_ForkedDeadGiant_LOD2 | companion | 6.4 x 4.66 x 9.73 | one-off | 2,276 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1171_ThicketRing_27Stems_LOD1 | companion | 4.42 x 4.47 x 3.8 | one-off | 27,084 | 0 | centre of the root stool at ground level |
| ORRA-1171_ThicketRing_27Stems_LOD2 | companion | 4.36 x 4.58 x 3.8 | one-off | 8,225 | 0 | centre of the root stool at ground level |
| ORRA-1172_CreepingConifer_DeadArms_LOD1 | companion | 3.81 x 3.54 x 1.87 | one-off | 25,901 | 0 | centre of the root stool at ground level |
| ORRA-1172_CreepingConifer_DeadArms_LOD2 | companion | 3.76 x 3.52 x 1.84 | one-off | 6,410 | 0 | centre of the root stool at ground level |
| ORRA-1174_ProppedLightSeeker_LOD1 | companion | 11.05 x 8.78 x 8.81 | one-off | 51,786 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1174_ProppedLightSeeker_LOD2 | companion | 11.13 x 8.79 x 8.82 | one-off | 16,322 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1176_UprootedGiant_LOD1 | companion | 11.65 x 3.36 x 3.05 | one-off | 11,852 | 0 | middle of the trunk at ground level, trunk lies along X, root plate at the -X end |
| ORRA-1176_UprootedGiant_LOD2 | companion | 11.61 x 3.36 x 3.06 | one-off | 2,871 | 0 | middle of the trunk at ground level, trunk lies along X, root plate at the -X end |
| ORRA-1177_StiltRoots_1m5_LOD1 | companion | 8.81 x 8.93 x 1.83 | one-off | 10,698 | 0 | centre of the root crown at ground level; the trunk seat is 1.5 m above it |
| ORRA-1177_StiltRoots_1m5_LOD2 | companion | 8.81 x 8.94 x 1.83 | one-off | 3,101 | 0 | centre of the root crown at ground level; the trunk seat is 1.5 m above it |
| ORRA-1178_HollowStump_Ferns_LOD1 | companion | 3.31 x 3.26 x 1.51 | one-off | 10,763 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1178_HollowStump_Ferns_LOD2 | companion | 3.36 x 3.28 x 1.42 | one-off | 1,920 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1661_WaveOak_PathArch_LOD1 | companion | 8.89 x 5.75 x 5.3 | one-off | 41,995 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1661_WaveOak_PathArch_LOD2 | companion | 8.9 x 5.73 x 5.32 | one-off | 12,973 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1664_CreepingPine_6m_LOD1 | companion | 6.88 x 3.14 x 2.69 | one-off | 26,675 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1664_CreepingPine_6m_LOD2 | companion | 6.96 x 3.14 x 2.72 | one-off | 8,163 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1665_FlagSpruce_Skirt_LOD1 | companion | 5.15 x 3.12 x 9.54 | one-off | 23,314 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1665_FlagSpruce_Skirt_LOD2 | companion | 5.16 x 3.09 x 9.57 | one-off | 6,842 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1666_FruitTree_StoneRing_LOD1 | companion | 5.16 x 4.08 x 3.15 | one-off | 38,595 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1666_FruitTree_StoneRing_LOD2 | companion | 5.15 x 4.11 x 3.18 | one-off | 11,738 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1667_StayedPollard_IronBand_LOD1 | companion | 5.42 x 4.23 x 5.08 | one-off | 11,557 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1667_StayedPollard_IronBand_LOD2 | companion | 5.39 x 4.23 x 5.1 | one-off | 3,970 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1668_ShornDropTree_LOD1 | companion | 7.45 x 4.8 x 3.53 | one-off | 45,035 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1668_ShornDropTree_LOD2 | companion | 7.51 x 4.78 x 3.5 | one-off | 14,233 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1669_CombedSnag_SpiralGrain_LOD1 | companion | 4.69 x 2.62 x 6.37 | one-off | 9,130 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1669_CombedSnag_SpiralGrain_LOD2 | companion | 4.6 x 2.62 x 6.36 | one-off | 1,742 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1670_StreamingWillow_LOD1 | companion | 6.97 x 4.98 x 5.9 | one-off | 43,614 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1670_StreamingWillow_LOD2 | companion | 6.96 x 5 x 5.9 | one-off | 15,533 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1671_LaidShrub_ThreeStools_LOD1 | companion | 4.93 x 2.07 x 2.2 | one-off | 12,202 | 0 | first root stool at ground level; the run goes along +X |
| ORRA-1671_LaidShrub_ThreeStools_LOD2 | companion | 5 x 1.99 x 2.23 | one-off | 3,313 | 0 | first root stool at ground level; the run goes along +X |
| ORRA-1672_KrummholzMat_4m_LOD1 | companion | 4.35 x 4.04 x 0.91 | one-off | 34,028 | 0 | weather edge of the mat at ground level, the mat creeps along +X |
| ORRA-1672_KrummholzMat_4m_LOD2 | companion | 4.37 x 4.04 x 0.91 | one-off | 8,396 | 0 | weather edge of the mat at ground level, the mat creeps along +X |
| ORRA-1673_ZigzagPaleTree_LOD1 | companion | 5.03 x 3.94 x 8.92 | one-off | 16,599 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1673_ZigzagPaleTree_LOD2 | companion | 5.15 x 4.06 x 8.88 | one-off | 5,673 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1674_OneWingTree_LOD1 | companion | 10.08 x 5.75 x 6.29 | one-off | 35,840 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1674_OneWingTree_LOD2 | companion | 10.11 x 5.69 x 6.26 | one-off | 11,365 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1676_SnappedOak_OnStump_LOD1 | companion | 9.73 x 3.76 x 2.43 | one-off | 13,346 | 0 | centre of the stump at ground level; the trunk lies along +X |
| ORRA-1676_SnappedOak_OnStump_LOD2 | companion | 9.62 x 3.6 x 2.44 | one-off | 3,015 | 0 | centre of the stump at ground level; the trunk lies along +X |
| ORRA-1677_CableRoots_Windward_LOD1 | companion | 7.13 x 8.44 x 1.19 | one-off | 7,905 | 0 | centre of the root crown at ground level; the trunk seat is 0.85 m above it |
| ORRA-1677_CableRoots_Windward_LOD2 | companion | 7.11 x 8.44 x 1.18 | one-off | 2,283 | 0 | centre of the root crown at ground level; the trunk seat is 0.85 m above it |
| ORRA-1678_RibbedStump_LeeFerns_LOD1 | companion | 3.18 x 2.54 x 1.38 | one-off | 9,416 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1678_RibbedStump_LeeFerns_LOD2 | companion | 3.16 x 2.54 x 1.35 | one-off | 1,941 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1679_BowedBirch_Arch_LOD1 | companion | 5.79 x 2.34 x 6.37 | one-off | 12,084 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1679_BowedBirch_Arch_LOD2 | companion | 5.7 x 2.42 x 6.39 | one-off | 4,717 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1680_WedgeHedge_2m_LOD1 | companion | 2.35 x 1.54 x 3.13 | one-off | 26,467 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-1680_WedgeHedge_2m_LOD2 | companion | 2.31 x 1.57 x 3.15 | one-off | 12,249 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-2162_ButtressOak_FloodLine_LOD1 | companion | 9.74 x 9.17 x 10.14 | one-off | 55,157 | 0 | trunk axis at ground level; the tree stands on flat meadow and has no bank side |
| ORRA-2162_ButtressOak_FloodLine_LOD2 | companion | 9.79 x 9.04 x 10.23 | one-off | 18,146 | 0 | trunk axis at ground level; the tree stands on flat meadow and has no bank side |
| ORRA-2164_StiltPine_TideEdge_LOD1 | companion | 4.02 x 4.68 x 7.09 | one-off | 22,726 | 0 | trunk axis at the level of the washed-out beach (z = 0); ordinary high water at z = 0.55 m |
| ORRA-2164_StiltPine_TideEdge_LOD2 | companion | 4.07 x 4.74 x 7.13 | one-off | 7,079 | 0 | trunk axis at the level of the washed-out beach (z = 0); ordinary high water at z = 0.55 m |
| ORRA-2165_BogSprucePair_LOD1 | companion | 3.1 x 2.46 x 7.81 | one-off | 18,401 | 0 | middle between the two stems at the moss surface |
| ORRA-2165_BogSprucePair_LOD2 | companion | 3.16 x 2.44 x 7.8 | one-off | 5,573 | 0 | middle between the two stems at the moss surface |
| ORRA-2166_BasinFruitTree_Post_LOD1 | companion | 3.91 x 5.09 x 4.55 | one-off | 26,443 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2166_BasinFruitTree_Post_LOD2 | companion | 3.95 x 5.08 x 4.65 | one-off | 7,986 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2167_CanalPollard_WallRoots_LOD1 | companion | 5.45 x 5.35 x 6.48 | one-off | 20,186 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2167_CanalPollard_WallRoots_LOD2 | companion | 5.47 x 5.32 x 6.44 | one-off | 5,573 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2168_SkimmingTree_LOD1 | companion | 6.28 x 6.7 x 3.8 | one-off | 43,264 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2168_SkimmingTree_LOD2 | companion | 6.27 x 6.75 x 3.72 | one-off | 13,687 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2169_DrownedSnag_LOD1 | companion | 3.16 x 3.02 x 7.49 | one-off | 8,159 | 0 | trunk axis on the bed of the pond; water surface at z = 1.0 m, trunk goes 0.6 m deeper into the mud |
| ORRA-2169_DrownedSnag_LOD2 | companion | 3.04 x 2.94 x 7.49 | one-off | 1,870 | 0 | trunk axis on the bed of the pond; water surface at z = 1.0 m, trunk goes 0.6 m deeper into the mud |
| ORRA-2170_LyingWillow_ShootRow_LOD1 | companion | 2.52 x 7.56 x 5.36 | one-off | 13,090 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2170_LyingWillow_ShootRow_LOD2 | companion | 2.52 x 7.56 x 5.39 | one-off | 3,411 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2171_RedRootThicket_LOD1 | companion | 3.84 x 1.98 x 2.66 | one-off | 23,106 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2171_RedRootThicket_LOD2 | companion | 3.93 x 2.1 x 2.62 | one-off | 4,699 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2172_HangingConifer_WetRock_LOD1 | companion | 3.16 x 1.37 x 3.09 | one-off | 36,276 | 0 | edge of the rock: top z = 0, rock face y = 0 looks to -Y |
| ORRA-2172_HangingConifer_WetRock_LOD2 | companion | 3.21 x 1.4 x 3.09 | one-off | 9,336 | 0 | edge of the rock: top z = 0, rock face y = 0 looks to -Y |
| ORRA-2173_KneeRootTree_LOD1 | companion | 4.82 x 5 x 7.96 | one-off | 18,916 | 0 | trunk axis at ground level; the ground is wet, water may stand up to z = 0.15 m |
| ORRA-2173_KneeRootTree_LOD2 | companion | 4.83 x 5.11 x 8 | one-off | 6,828 | 0 | trunk axis at ground level; the ground is wet, water may stand up to z = 0.15 m |
| ORRA-2174_LevelTrunk_OverWater_LOD1 | companion | 6.42 x 10 x 6.06 | one-off | 37,651 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2174_LevelTrunk_OverWater_LOD2 | companion | 6.33 x 9.98 x 6.09 | one-off | 10,740 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2175_DroopingFruitBough_LOD1 | companion | 1.99 x 1.67 x 1.38 | one-off | 9,734 | 0 | cut end of the bough, +X = growing direction; it hangs 1.3 m below that |
| ORRA-2175_DroopingFruitBough_LOD2 | companion | 1.98 x 1.68 x 1.39 | one-off | 1,381 | 0 | cut end of the bough, +X = growing direction; it hangs 1.3 m below that |
| ORRA-2176_TrunkBridge_LOD1 | companion | 7.26 x 2.45 x 1.45 | one-off | 9,514 | 0 | middle of the span at bank level (z = 0); the trunk lies along X |
| ORRA-2176_TrunkBridge_LOD2 | companion | 7.25 x 2.45 x 1.45 | one-off | 2,191 | 0 | middle of the span at bank level (z = 0); the trunk lies along X |
| ORRA-2178_DrownedStump_SedgeIsland_LOD1 | companion | 3.38 x 2.87 x 2.14 | one-off | 9,998 | 0 | stump axis at the water surface (z = 0); the foot goes 0.6 m deeper |
| ORRA-2178_DrownedStump_SedgeIsland_LOD2 | companion | 3.39 x 2.87 x 2.18 | one-off | 2,383 | 0 | stump axis at the water surface (z = 0); the foot goes 0.6 m deeper |
| ORRA-2179_HummockBirch_LOD1 | companion | 2.5 x 2.76 x 4.71 | one-off | 15,850 | 0 | middle of the hummock at the level of the wet ground |
| ORRA-2179_HummockBirch_LOD2 | companion | 2.46 x 2.6 x 4.72 | one-off | 5,693 | 0 | middle of the hummock at the level of the wet ground |
| ORRA-2180_LivingWillowSpiling_2m_LOD1 | companion | 2.36 x 0.81 x 2.98 | one-off | 20,732 | 0 | bank edge at the start of the 2 m module; bank top z = 0, bank face y = 0.04 m behind the weave |
| ORRA-2180_LivingWillowSpiling_2m_LOD2 | companion | 2.4 x 0.92 x 3 | one-off | 5,668 | 0 | bank edge at the start of the 2 m module; bank top z = 0, bank face y = 0.04 m behind the weave |
| ORRA-2661_SplitCoastOak_OneArm_LOD1 | companion | 9.44 x 4.02 x 5.48 | one-off | 22,197 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2661_SplitCoastOak_OneArm_LOD2 | companion | 9.42 x 4.08 x 5.5 | one-off | 6,030 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2662_StagheadOak_CableBrace_LOD1 | companion | 8.35 x 6.19 x 10.02 | one-off | 37,885 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2662_StagheadOak_CableBrace_LOD2 | companion | 8.28 x 6.22 x 9.94 | one-off | 9,523 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2664_LivingStripPine_LOD1 | companion | 4.4 x 2.96 x 5.91 | one-off | 17,636 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2664_LivingStripPine_LOD2 | companion | 4.38 x 2.8 x 5.96 | one-off | 4,118 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2665_BrokenTopSpruce_LOD1 | companion | 4.25 x 3.2 x 8.36 | one-off | 25,697 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2665_BrokenTopSpruce_LOD2 | companion | 4.22 x 3.2 x 8.37 | one-off | 6,876 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2666_BoltedFruitTree_LOD1 | companion | 5.04 x 3 x 3.94 | one-off | 19,224 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2666_BoltedFruitTree_LOD2 | companion | 5.11 x 3.09 x 3.84 | one-off | 5,542 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2667_StoneFilledPollard_LOD1 | companion | 3.56 x 3.37 x 5.01 | one-off | 12,789 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2667_StoneFilledPollard_LOD2 | companion | 3.63 x 3.37 x 5.01 | one-off | 2,990 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2668_LostLimbTree_LOD1 | companion | 8.23 x 7.01 x 4.73 | one-off | 35,650 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2668_LostLimbTree_LOD2 | companion | 8.16 x 7.03 x 4.8 | one-off | 9,989 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2669_SnagWithLastShoot_LOD1 | companion | 3.34 x 2.44 x 5.91 | one-off | 12,813 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2669_SnagWithLastShoot_LOD2 | companion | 3.31 x 2.44 x 5.92 | one-off | 3,749 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2670_WillowShell_LOD1 | companion | 5.84 x 4.42 x 5.31 | one-off | 31,800 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2670_WillowShell_LOD2 | companion | 5.88 x 4.46 x 5.37 | one-off | 8,836 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2671_BrokenShrub_NewShoots_LOD1 | companion | 3.11 x 3.25 x 1.41 | one-off | 12,669 | 0 | centre of the root stool at ground level |
| ORRA-2671_BrokenShrub_NewShoots_LOD2 | companion | 3.07 x 3.08 x 1.45 | one-off | 2,496 | 0 | centre of the root stool at ground level |
| ORRA-2672_HalfBrownConifer_LOD1 | companion | 3.02 x 3.36 x 0.98 | one-off | 15,224 | 0 | centre of the plant at ground level |
| ORRA-2672_HalfBrownConifer_LOD2 | companion | 3.06 x 3.23 x 1.02 | one-off | 3,293 | 0 | centre of the plant at ground level |
| ORRA-2673_WoundedPaleTree_LOD1 | companion | 3.97 x 3.9 x 9.23 | one-off | 13,486 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2673_WoundedPaleTree_LOD2 | companion | 3.92 x 3.95 x 9.06 | one-off | 3,789 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2674_SecondCrownTree_LOD1 | companion | 5.57 x 3.83 x 7.06 | one-off | 22,173 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2674_SecondCrownTree_LOD2 | companion | 5.49 x 3.93 x 7.11 | one-off | 6,042 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2676_FallenTree_StillGreen_LOD1 | companion | 8.52 x 4.42 x 4.16 | one-off | 36,116 | 0 | under the root collar at ground level; the trunk lies along +X |
| ORRA-2676_FallenTree_StillGreen_LOD2 | companion | 8.51 x 4.45 x 4.14 | one-off | 10,829 | 0 | under the root collar at ground level; the trunk lies along +X |
| ORRA-2677_WornPathRoots_LOD1 | companion | 6.13 x 5.01 x 0.6 | one-off | 7,988 | 0 | middle of the path at ground level; the path runs along X between y = -0.95 and 0.45, the trunk seat stands at y = 1.0 m |
| ORRA-2677_WornPathRoots_LOD2 | companion | 6.14 x 5.01 x 0.6 | one-off | 2,316 | 0 | middle of the path at ground level; the path runs along X between y = -0.95 and 0.45, the trunk seat stands at y = 1.0 m |
| ORRA-2679_HangingTopBirch_LOD1 | companion | 3.48 x 3.37 x 6.67 | one-off | 19,335 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2679_HangingTopBirch_LOD2 | companion | 3.4 x 3.4 x 6.67 | one-off | 5,468 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2680_GappyHedge_Wattle_2m_LOD1 | companion | 2.33 x 1.63 x 2.95 | one-off | 39,575 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-2680_GappyHedge_Wattle_2m_LOD2 | companion | 2.36 x 1.65 x 2.9 | one-off | 17,269 | 0 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-0166_FigTree_OldLeaning_LOD1 | companion | 5.82 x 5.31 x 4.75 | one-off | 38,301 | 0 | centre of the trunk at ground level (z = 0); the stem goes 0.3 m below ground; the crown leans towards +X |
| ORRA-0166_FigTree_OldLeaning_LOD2 | companion | 5.78 x 5.56 x 4.82 | one-off | 6,180 | 0 | centre of the trunk at ground level (z = 0); the stem goes 0.3 m below ground; the crown leans towards +X |
| ORRA-0165_Cypress_OldTwinTop_LOD1 | companion | 2.17 x 2 x 7.49 | one-off | 66,387 | 0 | centre of the stem at ground level (z = 0); the stem goes 0.3 m below ground |
| ORRA-0165_Cypress_OldTwinTop_LOD2 | companion | 2.21 x 2 x 7.54 | one-off | 20,935 | 0 | centre of the stem at ground level (z = 0); the stem goes 0.3 m below ground |
| ORRA-0175_PlaneBough_TopEdge_LOD1 | companion | 4.15 x 2.09 x 1.28 | one-off | 8,640 | 0 | cut end of the bough, 10 cm inside the stem or wall it grows from; it reaches 3.7 m towards +X |
| ORRA-0175_PlaneBough_TopEdge_LOD2 | companion | 3.98 x 2.15 x 1.28 | one-off | 1,397 | 0 | cut end of the bough, 10 cm inside the stem or wall it grows from; it reaches 3.7 m towards +X |
| ORRA-0175_PearBough_FromTheStem_LOD1 | companion | 2.98 x 0.83 x 0.86 | one-off | 9,957 | 0 | cut end of the bough, 10 cm inside the stem it grows from; it reaches 2.6 m towards +X |
| ORRA-0175_PearBough_FromTheStem_LOD2 | companion | 2.94 x 0.82 x 0.8 | one-off | 1,751 | 0 | cut end of the bough, 10 cm inside the stem it grows from; it reaches 2.6 m towards +X |
| ORRA-1162_FarTrees_LeafySlope60m_LOD1 | companion | 68.25 x 29.73 x 21.16 | one-off | 38,627 | 0 | foot of the slope, middle of the front row at ground level; the ground rises 1 : 2 towards +Y |
| ORRA-1162_FarTrees_LeafySlope60m_LOD2 | companion | 68.73 x 29.58 x 21.25 | one-off | 11,745 | 0 | foot of the slope, middle of the front row at ground level; the ground rises 1 : 2 towards +Y |

### Notes per asset

* **ORRA-0172_DwarfConifer_LOD1**: Level of detail 1 of ORRA-0172_DwarfConifer in Batch_007, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0172_DwarfConifer_LOD2**: Level of detail 2 of ORRA-0172_DwarfConifer in Batch_007, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0664_DunePine_GreenToGround_LOD1**: Level of detail 1 of ORRA-0664_DunePine_GreenToGround in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0664_DunePine_GreenToGround_LOD2**: Level of detail 2 of ORRA-0664_DunePine_GreenToGround in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0665_ConeSpruce_4m_LOD1**: Level of detail 1 of ORRA-0665_ConeSpruce_4m in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0665_ConeSpruce_4m_LOD2**: Level of detail 2 of ORRA-0665_ConeSpruce_4m in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0666_EspalierFruit_FourTiers_LOD1**: Level of detail 1 of ORRA-0666_EspalierFruit_FourTiers in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0666_EspalierFruit_FourTiers_LOD2**: Level of detail 2 of ORRA-0666_EspalierFruit_FourTiers in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0668_ThreeStemUmbrella_LOD1**: Level of detail 1 of ORRA-0668_ThreeStemUmbrella in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0668_ThreeStemUmbrella_LOD2**: Level of detail 2 of ORRA-0668_ThreeStemUmbrella in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0670_UprightWillow_LOD1**: Level of detail 1 of ORRA-0670_UprightWillow in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0670_UprightWillow_LOD2**: Level of detail 2 of ORRA-0670_UprightWillow in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0672_CushionConifer_LOD1**: Level of detail 1 of ORRA-0672_CushionConifer in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0672_CushionConifer_LOD2**: Level of detail 2 of ORRA-0672_CushionConifer in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0673_TwinPaleTree_LOD1**: Level of detail 1 of ORRA-0673_TwinPaleTree in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0673_TwinPaleTree_LOD2**: Level of detail 2 of ORRA-0673_TwinPaleTree in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0674_LightSeeker_SlimTrunk_LOD1**: Level of detail 1 of ORRA-0674_LightSeeker_SlimTrunk in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0674_LightSeeker_SlimTrunk_LOD2**: Level of detail 2 of ORRA-0674_LightSeeker_SlimTrunk in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0680_LowGardenHedge_2m_LOD1**: Level of detail 1 of ORRA-0680_LowGardenHedge_2m in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0680_LowGardenHedge_2m_LOD2**: Level of detail 2 of ORRA-0680_LowGardenHedge_2m in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1163_OpenGrownOak_LowFork_LOD1**: Level of detail 1 of ORRA-1163_OpenGrownOak_LowFork in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1163_OpenGrownOak_LowFork_LOD2**: Level of detail 2 of ORRA-1163_OpenGrownOak_LowFork in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1166_OldFruitTree_TimberProps_LOD1**: Level of detail 1 of ORRA-1166_OldFruitTree_TimberProps in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1166_OldFruitTree_TimberProps_LOD2**: Level of detail 2 of ORRA-1166_OldFruitTree_TimberProps in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1167_GiantKnuckleTree_LOD1**: Level of detail 1 of ORRA-1167_GiantKnuckleTree in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1167_GiantKnuckleTree_LOD2**: Level of detail 2 of ORRA-1167_GiantKnuckleTree in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1169_ForkedDeadGiant_LOD1**: Level of detail 1 of ORRA-1169_ForkedDeadGiant in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1169_ForkedDeadGiant_LOD2**: Level of detail 2 of ORRA-1169_ForkedDeadGiant in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1171_ThicketRing_27Stems_LOD1**: Level of detail 1 of ORRA-1171_ThicketRing_27Stems in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1171_ThicketRing_27Stems_LOD2**: Level of detail 2 of ORRA-1171_ThicketRing_27Stems in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1172_CreepingConifer_DeadArms_LOD1**: Level of detail 1 of ORRA-1172_CreepingConifer_DeadArms in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1172_CreepingConifer_DeadArms_LOD2**: Level of detail 2 of ORRA-1172_CreepingConifer_DeadArms in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1174_ProppedLightSeeker_LOD1**: Level of detail 1 of ORRA-1174_ProppedLightSeeker in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1174_ProppedLightSeeker_LOD2**: Level of detail 2 of ORRA-1174_ProppedLightSeeker in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1176_UprootedGiant_LOD1**: Level of detail 1 of ORRA-1176_UprootedGiant in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1176_UprootedGiant_LOD2**: Level of detail 2 of ORRA-1176_UprootedGiant in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1177_StiltRoots_1m5_LOD1**: Level of detail 1 of ORRA-1177_StiltRoots_1m5 in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1177_StiltRoots_1m5_LOD2**: Level of detail 2 of ORRA-1177_StiltRoots_1m5 in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1178_HollowStump_Ferns_LOD1**: Level of detail 1 of ORRA-1178_HollowStump_Ferns in Batch_030, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1178_HollowStump_Ferns_LOD2**: Level of detail 2 of ORRA-1178_HollowStump_Ferns in Batch_030, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1661_WaveOak_PathArch_LOD1**: Level of detail 1 of ORRA-1661_WaveOak_PathArch in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1661_WaveOak_PathArch_LOD2**: Level of detail 2 of ORRA-1661_WaveOak_PathArch in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1664_CreepingPine_6m_LOD1**: Level of detail 1 of ORRA-1664_CreepingPine_6m in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1664_CreepingPine_6m_LOD2**: Level of detail 2 of ORRA-1664_CreepingPine_6m in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1665_FlagSpruce_Skirt_LOD1**: Level of detail 1 of ORRA-1665_FlagSpruce_Skirt in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1665_FlagSpruce_Skirt_LOD2**: Level of detail 2 of ORRA-1665_FlagSpruce_Skirt in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1666_FruitTree_StoneRing_LOD1**: Level of detail 1 of ORRA-1666_FruitTree_StoneRing in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1666_FruitTree_StoneRing_LOD2**: Level of detail 2 of ORRA-1666_FruitTree_StoneRing in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1667_StayedPollard_IronBand_LOD1**: Level of detail 1 of ORRA-1667_StayedPollard_IronBand in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1667_StayedPollard_IronBand_LOD2**: Level of detail 2 of ORRA-1667_StayedPollard_IronBand in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1668_ShornDropTree_LOD1**: Level of detail 1 of ORRA-1668_ShornDropTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1668_ShornDropTree_LOD2**: Level of detail 2 of ORRA-1668_ShornDropTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1669_CombedSnag_SpiralGrain_LOD1**: Level of detail 1 of ORRA-1669_CombedSnag_SpiralGrain in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1669_CombedSnag_SpiralGrain_LOD2**: Level of detail 2 of ORRA-1669_CombedSnag_SpiralGrain in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1670_StreamingWillow_LOD1**: Level of detail 1 of ORRA-1670_StreamingWillow in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1670_StreamingWillow_LOD2**: Level of detail 2 of ORRA-1670_StreamingWillow in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1671_LaidShrub_ThreeStools_LOD1**: Level of detail 1 of ORRA-1671_LaidShrub_ThreeStools in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1671_LaidShrub_ThreeStools_LOD2**: Level of detail 2 of ORRA-1671_LaidShrub_ThreeStools in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1672_KrummholzMat_4m_LOD1**: Level of detail 1 of ORRA-1672_KrummholzMat_4m in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1672_KrummholzMat_4m_LOD2**: Level of detail 2 of ORRA-1672_KrummholzMat_4m in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1673_ZigzagPaleTree_LOD1**: Level of detail 1 of ORRA-1673_ZigzagPaleTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1673_ZigzagPaleTree_LOD2**: Level of detail 2 of ORRA-1673_ZigzagPaleTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1674_OneWingTree_LOD1**: Level of detail 1 of ORRA-1674_OneWingTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1674_OneWingTree_LOD2**: Level of detail 2 of ORRA-1674_OneWingTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1676_SnappedOak_OnStump_LOD1**: Level of detail 1 of ORRA-1676_SnappedOak_OnStump in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1676_SnappedOak_OnStump_LOD2**: Level of detail 2 of ORRA-1676_SnappedOak_OnStump in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1677_CableRoots_Windward_LOD1**: Level of detail 1 of ORRA-1677_CableRoots_Windward in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1677_CableRoots_Windward_LOD2**: Level of detail 2 of ORRA-1677_CableRoots_Windward in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1678_RibbedStump_LeeFerns_LOD1**: Level of detail 1 of ORRA-1678_RibbedStump_LeeFerns in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1678_RibbedStump_LeeFerns_LOD2**: Level of detail 2 of ORRA-1678_RibbedStump_LeeFerns in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1679_BowedBirch_Arch_LOD1**: Level of detail 1 of ORRA-1679_BowedBirch_Arch in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1679_BowedBirch_Arch_LOD2**: Level of detail 2 of ORRA-1679_BowedBirch_Arch in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1680_WedgeHedge_2m_LOD1**: Level of detail 1 of ORRA-1680_WedgeHedge_2m in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1680_WedgeHedge_2m_LOD2**: Level of detail 2 of ORRA-1680_WedgeHedge_2m in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2162_ButtressOak_FloodLine_LOD1**: Level of detail 1 of ORRA-2162_ButtressOak_FloodLine in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2162_ButtressOak_FloodLine_LOD2**: Level of detail 2 of ORRA-2162_ButtressOak_FloodLine in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2164_StiltPine_TideEdge_LOD1**: Level of detail 1 of ORRA-2164_StiltPine_TideEdge in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2164_StiltPine_TideEdge_LOD2**: Level of detail 2 of ORRA-2164_StiltPine_TideEdge in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2165_BogSprucePair_LOD1**: Level of detail 1 of ORRA-2165_BogSprucePair in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2165_BogSprucePair_LOD2**: Level of detail 2 of ORRA-2165_BogSprucePair in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2166_BasinFruitTree_Post_LOD1**: Level of detail 1 of ORRA-2166_BasinFruitTree_Post in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2166_BasinFruitTree_Post_LOD2**: Level of detail 2 of ORRA-2166_BasinFruitTree_Post in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2167_CanalPollard_WallRoots_LOD1**: Level of detail 1 of ORRA-2167_CanalPollard_WallRoots in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2167_CanalPollard_WallRoots_LOD2**: Level of detail 2 of ORRA-2167_CanalPollard_WallRoots in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2168_SkimmingTree_LOD1**: Level of detail 1 of ORRA-2168_SkimmingTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2168_SkimmingTree_LOD2**: Level of detail 2 of ORRA-2168_SkimmingTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2169_DrownedSnag_LOD1**: Level of detail 1 of ORRA-2169_DrownedSnag in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2169_DrownedSnag_LOD2**: Level of detail 2 of ORRA-2169_DrownedSnag in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2170_LyingWillow_ShootRow_LOD1**: Level of detail 1 of ORRA-2170_LyingWillow_ShootRow in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2170_LyingWillow_ShootRow_LOD2**: Level of detail 2 of ORRA-2170_LyingWillow_ShootRow in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2171_RedRootThicket_LOD1**: Level of detail 1 of ORRA-2171_RedRootThicket in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2171_RedRootThicket_LOD2**: Level of detail 2 of ORRA-2171_RedRootThicket in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2172_HangingConifer_WetRock_LOD1**: Level of detail 1 of ORRA-2172_HangingConifer_WetRock in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2172_HangingConifer_WetRock_LOD2**: Level of detail 2 of ORRA-2172_HangingConifer_WetRock in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2173_KneeRootTree_LOD1**: Level of detail 1 of ORRA-2173_KneeRootTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2173_KneeRootTree_LOD2**: Level of detail 2 of ORRA-2173_KneeRootTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2174_LevelTrunk_OverWater_LOD1**: Level of detail 1 of ORRA-2174_LevelTrunk_OverWater in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2174_LevelTrunk_OverWater_LOD2**: Level of detail 2 of ORRA-2174_LevelTrunk_OverWater in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2175_DroopingFruitBough_LOD1**: Level of detail 1 of ORRA-2175_DroopingFruitBough in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2175_DroopingFruitBough_LOD2**: Level of detail 2 of ORRA-2175_DroopingFruitBough in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2176_TrunkBridge_LOD1**: Level of detail 1 of ORRA-2176_TrunkBridge in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2176_TrunkBridge_LOD2**: Level of detail 2 of ORRA-2176_TrunkBridge in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2178_DrownedStump_SedgeIsland_LOD1**: Level of detail 1 of ORRA-2178_DrownedStump_SedgeIsland in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2178_DrownedStump_SedgeIsland_LOD2**: Level of detail 2 of ORRA-2178_DrownedStump_SedgeIsland in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2179_HummockBirch_LOD1**: Level of detail 1 of ORRA-2179_HummockBirch in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2179_HummockBirch_LOD2**: Level of detail 2 of ORRA-2179_HummockBirch in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2180_LivingWillowSpiling_2m_LOD1**: Level of detail 1 of ORRA-2180_LivingWillowSpiling_2m in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2180_LivingWillowSpiling_2m_LOD2**: Level of detail 2 of ORRA-2180_LivingWillowSpiling_2m in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2661_SplitCoastOak_OneArm_LOD1**: Level of detail 1 of ORRA-2661_SplitCoastOak_OneArm in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2661_SplitCoastOak_OneArm_LOD2**: Level of detail 2 of ORRA-2661_SplitCoastOak_OneArm in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2662_StagheadOak_CableBrace_LOD1**: Level of detail 1 of ORRA-2662_StagheadOak_CableBrace in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2662_StagheadOak_CableBrace_LOD2**: Level of detail 2 of ORRA-2662_StagheadOak_CableBrace in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2664_LivingStripPine_LOD1**: Level of detail 1 of ORRA-2664_LivingStripPine in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2664_LivingStripPine_LOD2**: Level of detail 2 of ORRA-2664_LivingStripPine in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2665_BrokenTopSpruce_LOD1**: Level of detail 1 of ORRA-2665_BrokenTopSpruce in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2665_BrokenTopSpruce_LOD2**: Level of detail 2 of ORRA-2665_BrokenTopSpruce in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2666_BoltedFruitTree_LOD1**: Level of detail 1 of ORRA-2666_BoltedFruitTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2666_BoltedFruitTree_LOD2**: Level of detail 2 of ORRA-2666_BoltedFruitTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2667_StoneFilledPollard_LOD1**: Level of detail 1 of ORRA-2667_StoneFilledPollard in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2667_StoneFilledPollard_LOD2**: Level of detail 2 of ORRA-2667_StoneFilledPollard in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2668_LostLimbTree_LOD1**: Level of detail 1 of ORRA-2668_LostLimbTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2668_LostLimbTree_LOD2**: Level of detail 2 of ORRA-2668_LostLimbTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2669_SnagWithLastShoot_LOD1**: Level of detail 1 of ORRA-2669_SnagWithLastShoot in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2669_SnagWithLastShoot_LOD2**: Level of detail 2 of ORRA-2669_SnagWithLastShoot in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2670_WillowShell_LOD1**: Level of detail 1 of ORRA-2670_WillowShell in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2670_WillowShell_LOD2**: Level of detail 2 of ORRA-2670_WillowShell in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2671_BrokenShrub_NewShoots_LOD1**: Level of detail 1 of ORRA-2671_BrokenShrub_NewShoots in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2671_BrokenShrub_NewShoots_LOD2**: Level of detail 2 of ORRA-2671_BrokenShrub_NewShoots in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2672_HalfBrownConifer_LOD1**: Level of detail 1 of ORRA-2672_HalfBrownConifer in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2672_HalfBrownConifer_LOD2**: Level of detail 2 of ORRA-2672_HalfBrownConifer in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2673_WoundedPaleTree_LOD1**: Level of detail 1 of ORRA-2673_WoundedPaleTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2673_WoundedPaleTree_LOD2**: Level of detail 2 of ORRA-2673_WoundedPaleTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2674_SecondCrownTree_LOD1**: Level of detail 1 of ORRA-2674_SecondCrownTree in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2674_SecondCrownTree_LOD2**: Level of detail 2 of ORRA-2674_SecondCrownTree in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2676_FallenTree_StillGreen_LOD1**: Level of detail 1 of ORRA-2676_FallenTree_StillGreen in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2676_FallenTree_StillGreen_LOD2**: Level of detail 2 of ORRA-2676_FallenTree_StillGreen in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2677_WornPathRoots_LOD1**: Level of detail 1 of ORRA-2677_WornPathRoots in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2677_WornPathRoots_LOD2**: Level of detail 2 of ORRA-2677_WornPathRoots in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2679_HangingTopBirch_LOD1**: Level of detail 1 of ORRA-2679_HangingTopBirch in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2679_HangingTopBirch_LOD2**: Level of detail 2 of ORRA-2679_HangingTopBirch in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2680_GappyHedge_Wattle_2m_LOD1**: Level of detail 1 of ORRA-2680_GappyHedge_Wattle_2m in Batch_052, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-2680_GappyHedge_Wattle_2m_LOD2**: Level of detail 2 of ORRA-2680_GappyHedge_Wattle_2m in Batch_052, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0166_FigTree_OldLeaning_LOD1**: Level of detail 1 of ORRA-0166_FigTree_OldLeaning in Batch_074, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0166_FigTree_OldLeaning_LOD2**: Level of detail 2 of ORRA-0166_FigTree_OldLeaning in Batch_074, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0165_Cypress_OldTwinTop_LOD1**: Level of detail 1 of ORRA-0165_Cypress_OldTwinTop in Batch_077, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0165_Cypress_OldTwinTop_LOD2**: Level of detail 2 of ORRA-0165_Cypress_OldTwinTop in Batch_077, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0175_PlaneBough_TopEdge_LOD1**: Level of detail 1 of ORRA-0175_PlaneBough_TopEdge in Batch_077, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0175_PlaneBough_TopEdge_LOD2**: Level of detail 2 of ORRA-0175_PlaneBough_TopEdge in Batch_077, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0175_PearBough_FromTheStem_LOD1**: Level of detail 1 of ORRA-0175_PearBough_FromTheStem in Batch_079, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-0175_PearBough_FromTheStem_LOD2**: Level of detail 2 of ORRA-0175_PearBough_FromTheStem in Batch_079, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1162_FarTrees_LeafySlope60m_LOD1**: Level of detail 1 of ORRA-1162_FarTrees_LeafySlope60m in Batch_080, not a new design: import it as LOD 1 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.
* **ORRA-1162_FarTrees_LeafySlope60m_LOD2**: Level of detail 2 of ORRA-1162_FarTrees_LeafySlope60m in Batch_080, not a new design: import it as LOD 2 of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFig | 0.8 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 111 passed clean, 41 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0666_EspalierFruit_FourTiers_LOD1: uv_area: 64 of 8062 triangles (0.79%) have no UV area
* ORRA-0670_UprightWillow_LOD2: normals: 0 zero-length/non-finite, 1.43% of corners oppose their face
* ORRA-0674_LightSeeker_SlimTrunk_LOD1: normals: 0 zero-length/non-finite, 1.01% of corners oppose their face
* ORRA-0680_LowGardenHedge_2m_LOD2: uv_area: 30 of 5539 triangles (0.54%) have no UV area
* ORRA-1166_OldFruitTree_TimberProps_LOD1: uv_area: 208 of 33615 triangles (0.62%) have no UV area
* ORRA-1167_GiantKnuckleTree_LOD1: normals: 0 zero-length/non-finite, 2.55% of corners oppose their face
* ORRA-1167_GiantKnuckleTree_LOD2: normals: 0 zero-length/non-finite, 3.01% of corners oppose their face
* ORRA-1171_ThicketRing_27Stems_LOD1: normals: 0 zero-length/non-finite, 1.51% of corners oppose their face
* ORRA-1171_ThicketRing_27Stems_LOD2: normals: 0 zero-length/non-finite, 1.65% of corners oppose their face
* ORRA-1174_ProppedLightSeeker_LOD1: normals: 0 zero-length/non-finite, 1.09% of corners oppose their face
* ORRA-1178_HollowStump_Ferns_LOD1: uv_area: 56 of 10763 triangles (0.52%) have no UV area
* ORRA-1178_HollowStump_Ferns_LOD2: uv_area: 56 of 1920 triangles (2.92%) have no UV area
* ORRA-1667_StayedPollard_IronBand_LOD1: normals: 0 zero-length/non-finite, 1.34% of corners oppose their face
* ORRA-1668_ShornDropTree_LOD1: normals: 0 zero-length/non-finite, 1.18% of corners oppose their face
* ORRA-1668_ShornDropTree_LOD2: normals: 0 zero-length/non-finite, 1.07% of corners oppose their face
* ORRA-1670_StreamingWillow_LOD2: normals: 0 zero-length/non-finite, 1.75% of corners oppose their face
* ORRA-1671_LaidShrub_ThreeStools_LOD1: normals: 0 zero-length/non-finite, 2.50% of corners oppose their face
* ORRA-1671_LaidShrub_ThreeStools_LOD2: normals: 0 zero-length/non-finite, 2.45% of corners oppose their face
* ORRA-1673_ZigzagPaleTree_LOD1: normals: 0 zero-length/non-finite, 1.48% of corners oppose their face
* ORRA-1673_ZigzagPaleTree_LOD2: normals: 0 zero-length/non-finite, 1.48% of corners oppose their face
* ORRA-1674_OneWingTree_LOD1: normals: 0 zero-length/non-finite, 1.67% of corners oppose their face
* ORRA-1674_OneWingTree_LOD2: normals: 0 zero-length/non-finite, 1.78% of corners oppose their face
* ORRA-1680_WedgeHedge_2m_LOD1: normals: 0 zero-length/non-finite, 1.13% of corners oppose their face
* ORRA-1680_WedgeHedge_2m_LOD2: normals: 0 zero-length/non-finite, 1.14% of corners oppose their face
* ORRA-2167_CanalPollard_WallRoots_LOD1: normals: 0 zero-length/non-finite, 2.30% of corners oppose their face
* ORRA-2167_CanalPollard_WallRoots_LOD2: normals: 0 zero-length/non-finite, 2.67% of corners oppose their face
* ORRA-2168_SkimmingTree_LOD1: normals: 0 zero-length/non-finite, 1.32% of corners oppose their face
* ORRA-2168_SkimmingTree_LOD2: normals: 0 zero-length/non-finite, 1.29% of corners oppose their face
* ORRA-2171_RedRootThicket_LOD2: normals: 0 zero-length/non-finite, 2.94% of corners oppose their face
* ORRA-2662_StagheadOak_CableBrace_LOD1: normals: 0 zero-length/non-finite, 1.46% of corners oppose their face
* ORRA-2662_StagheadOak_CableBrace_LOD2: normals: 0 zero-length/non-finite, 1.75% of corners oppose their face
* ORRA-2666_BoltedFruitTree_LOD1: normals: 0 zero-length/non-finite, 1.41% of corners oppose their face
* ORRA-2666_BoltedFruitTree_LOD2: normals: 0 zero-length/non-finite, 1.80% of corners oppose their face
* ORRA-2669_SnagWithLastShoot_LOD1: normals: 0 zero-length/non-finite, 1.00% of corners oppose their face
* ORRA-2670_WillowShell_LOD2: normals: 0 zero-length/non-finite, 1.22% of corners oppose their face
* ORRA-2671_BrokenShrub_NewShoots_LOD2: normals: 0 zero-length/non-finite, 1.31% of corners oppose their face
* ORRA-2676_FallenTree_StillGreen_LOD1: normals: 0 zero-length/non-finite, 2.03% of corners oppose their face
* ORRA-2676_FallenTree_StillGreen_LOD2: normals: 0 zero-length/non-finite, 2.02% of corners oppose their face
* ORRA-0166_FigTree_OldLeaning_LOD1: texel_density: M_BM_FoodSkins: 2.62x the density its 1.0 m tile implies
* ORRA-0166_FigTree_OldLeaning_LOD2: texel_density: M_BM_FoodSkins: 2.56x the density its 1.0 m tile implies
* ORRA-0175_PlaneBough_TopEdge_LOD1: degenerate_triangles: 2 of 8640 triangles have (near) zero area
* ORRA-0175_PlaneBough_TopEdge_LOD1: normals: 0 zero-length/non-finite, 5.52% of corners oppose their face

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each mesh alone, close by: **from this distance the enlarged leaves are plain to see, that is expected.** `previews/_compare_<plant>.png` shows level 0, 1 and 2 side by side: above close by, below at the distance where the lighter level takes over.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 152 files, no failure, 41 with a notice. On 34 meshes 1.0 to 5.5 % of the leaf corners carry a normal that points away from their face; that is the soft leaf shading taken over from level 0. On 5 meshes 0.5 to 2.9 % of the triangles have no UV area. `0166_FigTree` has a fruit skin 2.6 times as fine as usual, as at level 0. `0175_PlaneBough_LOD1` has two triangles without area.
* **Material slots:** each level has the slots of level 0 in the same order, and none of them is empty.
* **Colours, outline and stones, read from the FBX files** (`tools/leaf_lod/check_levels.py`): moss, damp and grime agree with level 0 to within 0.06 of 1, no level reaches more than 4 % (or 12 cm) further in or out than level 0, and no stone of level 0 is missing: 152 of 152. This test was written during this batch, because the first build had the vertex colours far too weak and had lost small stones and root flares at LOD 2. Both were repaired before publishing, and all 152 meshes were built anew.
* **Direction of the faces:** 152 of 152 as meant. One mesh (`2662_StagheadOak_LOD2`) had failed: a stub of three loose triangles showed its back; it was taken out.
* **Looking in from outside:** 76 of 152 closed. On the other 76 (23 of them LOD 1) you can look into open ends of branches: 0.3 to 7.3 % of the view rays, the most on `1163_OpenGrownOak_LOD2`. The roots `1177`, `1677` and `2677` show the same number as at level 0. On `1678_RibbedStump` (7.1 %) most of it is a false alarm, because the check does not see the cut top; what is real there is a gap of about 3 cm between the cut top and the rim of the trunk.
* **Faces in the same plane:** three meshes have leaves that lie on each other, 4 to 9 cm2 (`0165` LOD 1, `1670` LOD 2, `2164` LOD 1).
* **Compared with level 0** at the distance where the level takes over: area covered 0.99 to 1.02 of level 0 (LOD 1) and 0.95 to 1.02 (LOD 2); outlines overlap by 0.69 to 1.00 and 0.59 to 0.98; mean colour differs by at most 4.1 and 9.4 of 255, the most on `0670_UprightWillow` and `2175_DroopingFruitBough`.
* **`attach_lods.py`:** 16 of 16 tests passed against a stand-in for the editor functions (dry run, staging folder only, refuses without a project name, stops when the engine lacks a function). It has never run in Unreal.

## Known weak points

* From close by LOD 2 looks coarse: big leaves, bare twigs. It is made for the distance in the table.
* From below and close by you can look into open branch ends at LOD 2.
* `0680_LowGardenHedge` has dark boards inside that keep the light out. They stay in every level; from close by they show between the thinned leaves.
* `2672_HalfBrownConifer` changes colour at LOD 2: the dead half is pale grey at level 0 and 1 and brown at LOD 2, because the fine dead twigs are gone and the brown needles stay. At 18 m you can still see it.
* The change from one level to the next is a jump. Dithered LOD transition in the material softens it.
* Leaves that stay are bigger, so their shadows on the ground have fewer and larger spots of light.
* Nobody has measured the gain in the engine. Section 4 is arithmetic on the placed pieces.
* The bushes and ground covers of the library (about 125 plants, most below 20,000 triangles) have no lighter versions yet; `tools/leaf_lod` can make them in the same way.

## Rebuild
`python calibrate.py` measures the growth again (about twenty minutes, result `lod_table.json`), `python generator.py --skip-textures --previews` rebuilds the meshes, `python make_plan.py` writes the tables. All of it needs the whole repository.
