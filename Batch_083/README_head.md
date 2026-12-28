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
