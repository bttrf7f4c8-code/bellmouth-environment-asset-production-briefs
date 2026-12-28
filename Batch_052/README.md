# Batch_052 - Trees and woody vegetation: wind-shaped, water-edge and damaged forms

Catalog rows **ORRA-1661 to 1680** (variant V4, canopy shaped by the wind), **ORRA-2161 to 2180** (variant V5, growth at the water's edge) and **ORRA-2661 to 2680** (variant V6, sparse and damaged,
but alive): 60 plants. With Batch_007 (`ORRA-0161` to `0180`) and Batch_030 (`0661` to `0680`, `1161` to `1180`) every tree of the catalog now has six forms.

None is a scaled or mirrored copy. Every skeleton was grown again with its own trunk, crown space and history. Bark, leaves and the shared leaf atlas are those of Batch_007, so all sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
All directions are Blender axes. The FBX import mirrors Y, so a yaw in Unreal has the opposite sign.

* **Wind trees (`1661` to `1680`): the wind blows along local +X, towards the fixed sun.** Every plant on one coast must point the same way: turn +X to the sun and vary the yaw by no more than 15 degrees.
  Only the hedge `1680` is different: there the wind blows across the module, along +Y.
* **Water trees (`2161` to `2180`): the water lies on the -Y side and the edge of the bank is y = 0, its top z = 0.** This applies to `2161`, `2166`, `2167`, `2168`, `2170`, `2171`, `2172` (a rock edge), `2174` and `2180`.
  The other eleven stand in or next to water and turn freely (`2176` and `2177` follow their stream); their notes give the water level.
* **Damaged trees (`2661` to `2680`)** turn freely, except `2674` (+X to the sun) and the hedge.
* **Pivot** at the middle of the trunk on the ground, stem about 0.3 m deeper, unless the asset table says otherwise.
* **Wind data** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The bend of the wind trees is modelled; the material should only make the tips tremble.
* **Collision:** trunks, heavy limbs and walls only. Leaves, twigs, ropes and hanging curtains never block.

## Where they belong
| Place | Pieces |
|---|---|
| Ridge, headland, open coast | `1661` oak that arches over a path, `1662` half-crown oak, `1664` creeping pine, `1665` flag spruce, `1672` conifer mat, `1674` one-wing tree, `1677` blown-out roots, `1679` bowed birch (it and `1661` serve as gates over a path) |
| Farm and garden on a windy slope | `1666` fruit tree behind a stone ring, `1680` wedge hedge, `1663` tied sapling, `1668` shorn tree, `2666` bolted fruit tree, `2680` hedge with a patched gap |
| Quay, canal, street | `1667` stayed pollard, `2167` canal pollard with burst coping, `2667` old pollard filled with stones |
| River bank | `2161` oak with a swimming rope, `2168` boughs that touch the water, `2170` willow that lies and grows on, `2171` red-root thicket, `2174` level trunk, `2180` living willow bank protection, `2176` trunk bridge, `2177` root weir |
| Pond, bog, tidal inlet | `2169` drowned snag, `2178` stump island, `2165` two tipping spruces, `2173` tree with knee roots, `2179` birch on a hummock, `2164` pine on stilt roots |
| Flood meadow | `2162` oak with the mark of the last flood, `2163` seedlings on a drift log |
| Old wood | `2662` stag-headed oak with a cable, `2669` ivy snag with one living branch, `2665` spruce with new tops, `2670` willow shell, `2673` tree with stripped bark, `2676` fallen tree in leaf, `2677` roots on a path, `2678` stump with a living rim |
| After a storm | `2661` split oak, `2668` tree with a fresh tear and the limb below it, `2674` hanging crown, `2675` torn twig, `2679` birch with a hanging top, `2671` broken shrub |

## Pieces that fit together
* `1675` (streaming branch) is a branch of `1666`; `2175` (drooping bough) of `2166`; `2675` (torn twig) belongs into `2666` or `2668`.
* `1677` takes a trunk of 0.30 to 0.37 m radius at (0.12, 0, 0.83), `2677` one of 0.28 to 0.34 m at (0, 0.98, 0.42), `2177` two of 0.25 to 0.31 m. The dark tops of these seats are meant to be covered.
* `1680`, `2180` and `2680` are 2 m modules along X. `2680` joins `0180` and `0680`.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1661_WaveOak_PathArch | primary | 8.86 x 5.71 x 5.27 | one-off | 113,207 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1662_HalfCrownOak_StubSide | primary | 8.72 x 7.77 x 9.4 | one-off | 141,575 | 7 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1663_BentSapling_PegRope | primary | 2.22 x 0.58 x 1.73 | one-off | 10,703 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1664_CreepingPine_6m | primary | 6.9 x 3.14 x 2.69 | one-off | 71,048 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1665_FlagSpruce_Skirt | primary | 5.17 x 3.13 x 9.67 | one-off | 62,701 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1666_FruitTree_StoneRing | primary | 5.14 x 4.05 x 3.15 | one-off | 104,850 | 8 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1667_StayedPollard_IronBand | primary | 5.42 x 4.19 x 5.05 | one-off | 31,516 | 3 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1668_ShornDropTree | primary | 7.5 x 4.75 x 3.5 | one-off | 120,055 | 3 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1669_CombedSnag_SpiralGrain | primary | 4.69 x 2.62 x 6.37 | one-off | 25,508 | 10 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1670_StreamingWillow | primary | 6.97 x 4.99 x 5.9 | one-off | 81,475 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1671_LaidShrub_ThreeStools | primary | 4.92 x 2.03 x 2.18 | one-off | 33,172 | 1 | first root stool at ground level; the run goes along +X |
| ORRA-1672_KrummholzMat_4m | primary | 4.36 x 4.04 x 0.9 | one-off | 91,889 | 1 | weather edge of the mat at ground level, the mat creeps along +X |
| ORRA-1673_ZigzagPaleTree | primary | 5.1 x 4.07 x 8.95 | one-off | 44,872 | 7 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1674_OneWingTree | primary | 10.11 x 5.69 x 6.27 | one-off | 96,095 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1675_StreamingFruitBranch | primary | 1.7 x 0.91 x 0.34 | one-off | 10,864 | 0 | cut end of the branch, +X = growing direction and lee side |
| ORRA-1676_SnappedOak_OnStump | primary | 9.73 x 3.76 x 2.43 | one-off | 35,186 | 7 | centre of the stump at ground level; the trunk lies along +X |
| ORRA-1677_CableRoots_Windward | primary | 7.13 x 8.44 x 1.18 | one-off | 22,526 | 30 | centre of the root crown at ground level; the trunk seat is 0.85 m above it |
| ORRA-1678_RibbedStump_LeeFerns | primary | 3.17 x 2.54 x 1.37 | one-off | 25,713 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1679_BowedBirch_Arch | primary | 5.77 x 2.37 x 6.37 | one-off | 30,907 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1680_WedgeHedge_2m | primary | 2.31 x 1.5 x 3.12 | 2 x 0 x 0 | 63,763 | 1 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-2161_BankOak_WaterArm | primary | 4.78 x 9.2 x 7.07 | one-off | 103,991 | 15 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2162_ButtressOak_FloodLine | primary | 9.73 x 9.1 x 10.14 | one-off | 148,995 | 12 | trunk axis at ground level; the tree stands on flat meadow and has no bank side |
| ORRA-2163_DriftlogNursery | primary | 3.37 x 0.8 x 1.81 | one-off | 17,103 | 3 | middle of the log at ground level, the log lies along X |
| ORRA-2164_StiltPine_TideEdge | primary | 4.02 x 4.69 x 7.13 | one-off | 60,904 | 32 | trunk axis at the level of the washed-out beach (z = 0); ordinary high water at z = 0.55 m |
| ORRA-2165_BogSprucePair | primary | 3.14 x 2.46 x 7.82 | one-off | 49,920 | 6 | middle between the two stems at the moss surface |
| ORRA-2166_BasinFruitTree_Post | primary | 3.91 x 5.06 x 4.57 | one-off | 70,358 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2167_CanalPollard_WallRoots | primary | 5.41 x 5.36 x 6.47 | one-off | 54,691 | 8 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2168_SkimmingTree | primary | 6.29 x 6.75 x 3.77 | one-off | 115,821 | 7 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2169_DrownedSnag | primary | 3.16 x 3.02 x 7.5 | one-off | 22,823 | 11 | trunk axis on the bed of the pond; water surface at z = 1.0 m, trunk goes 0.6 m deeper into the mud |
| ORRA-2170_LyingWillow_ShootRow | primary | 2.52 x 7.56 x 5.38 | one-off | 36,530 | 13 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2171_RedRootThicket | primary | 3.85 x 1.96 x 2.67 | one-off | 62,278 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2172_HangingConifer_WetRock | primary | 3.2 x 1.37 x 3.11 | one-off | 97,099 | 1 | edge of the rock: top z = 0, rock face y = 0 looks to -Y |
| ORRA-2173_KneeRootTree | primary | 4.82 x 5 x 7.96 | one-off | 51,163 | 19 | trunk axis at ground level; the ground is wet, water may stand up to z = 0.15 m |
| ORRA-2174_LevelTrunk_OverWater | primary | 6.39 x 9.98 x 6.03 | one-off | 100,958 | 17 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2175_DroopingFruitBough | primary | 1.96 x 1.66 x 1.38 | one-off | 26,924 | 0 | cut end of the bough, +X = growing direction; it hangs 1.3 m below that |
| ORRA-2176_TrunkBridge | primary | 7.26 x 2.45 x 1.45 | one-off | 25,708 | 4 | middle of the span at bank level (z = 0); the trunk lies along X |
| ORRA-2177_RootWeir | primary | 4.58 x 0.85 x 1.62 | one-off | 19,426 | 35 | middle of the stream at bank level (z = 0), flow to -Y, stream bed about z = -0.8 m |
| ORRA-2178_DrownedStump_SedgeIsland | primary | 3.38 x 2.87 x 2.12 | one-off | 26,272 | 1 | stump axis at the water surface (z = 0); the foot goes 0.6 m deeper |
| ORRA-2179_HummockBirch | primary | 2.51 x 2.72 x 4.72 | one-off | 38,166 | 1 | middle of the hummock at the level of the wet ground |
| ORRA-2180_LivingWillowSpiling_2m | primary | 2.38 x 0.82 x 2.99 | 2 x 0 x 0 | 57,389 | 1 | bank edge at the start of the 2 m module; bank top z = 0, bank face y = 0.04 m behind the weave |
| ORRA-2661_SplitCoastOak_OneArm | primary | 9.45 x 4.08 x 5.49 | one-off | 60,752 | 8 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2662_StagheadOak_CableBrace | primary | 8.32 x 6.17 x 10.02 | one-off | 102,181 | 22 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2663_GnawedSapling_Splint | primary | 0.79 x 0.74 x 2.15 | one-off | 7,976 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2664_LivingStripPine | primary | 4.4 x 2.97 x 5.91 | one-off | 48,170 | 11 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2665_BrokenTopSpruce | primary | 4.28 x 3.22 x 8.36 | one-off | 69,449 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2666_BoltedFruitTree | primary | 5.1 x 2.96 x 3.94 | one-off | 50,615 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2667_StoneFilledPollard | primary | 3.54 x 3.37 x 5.01 | one-off | 35,497 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2668_LostLimbTree | primary | 8.21 x 6.98 x 4.74 | one-off | 96,478 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2669_SnagWithLastShoot | primary | 3.32 x 2.44 x 5.91 | one-off | 34,853 | 3 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2670_WillowShell | primary | 5.92 x 4.41 x 5.3 | one-off | 87,753 | 9 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2671_BrokenShrub_NewShoots | primary | 3.12 x 3.25 x 1.41 | one-off | 34,753 | 0 | centre of the root stool at ground level |
| ORRA-2672_HalfBrownConifer | primary | 3.08 x 3.36 x 0.98 | one-off | 40,155 | 1 | centre of the plant at ground level |
| ORRA-2673_WoundedPaleTree | primary | 3.92 x 3.9 x 9.23 | one-off | 36,206 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2674_SecondCrownTree | primary | 5.57 x 3.81 x 7.05 | one-off | 59,754 | 9 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2675_TornFruitTwig | primary | 0.61 x 0.47 x 1.16 | one-off | 3,584 | 0 | cut end of the twig, +X = growing direction; the torn part hangs 0.8 m below |
| ORRA-2676_FallenTree_StillGreen | primary | 8.49 x 4.39 x 4.13 | one-off | 97,922 | 10 | under the root collar at ground level; the trunk lies along +X |
| ORRA-2677_WornPathRoots | primary | 6.13 x 5.01 x 0.6 | one-off | 22,735 | 13 | middle of the path at ground level; the path runs along X between y = -0.95 and 0.45, the trunk seat stands at y = 1.0 m |
| ORRA-2678_LivingRimStump | primary | 1.8 x 2.19 x 2 | one-off | 13,799 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2679_HangingTopBirch | primary | 3.47 x 3.38 x 6.69 | one-off | 51,134 | 3 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-2680_GappyHedge_Wattle_2m | primary | 2.34 x 1.59 x 2.94 | 2 x 0 x 0 | 97,619 | 3 | centre line of the hedge at ground level, start of the 2 m module |

### Notes per asset

* **ORRA-1661_WaveOak_PathArch**: The wind blows along +X. Oak that has gone over like a wave: a path of 2.5 m along local Y passes under the arch between x = 2.2 and 5.2 m, 2.6 m clear; on the far side the leaves come down to knee height. A gate made by the wind.
* **ORRA-1662_HalfCrownOak_StubSide**: The wind blows along +X. Full-grown oak with half a crown: the whole weather side is a row of grey stubs, the leaves begin behind the trunk and climb at 32 degrees to 9 m. On ridges and at field corners; several in a row all lean one way.
* **ORRA-1663_BentSapling_PegRope**: The wind blows along +X. Oak seedling of about eight years, 1.25 m high, bent through a quarter circle. Somebody has weighted its feet with stones and tied it to a peg on the weather side. The rope lies up to 0.6 m high: no collision.
* **ORRA-1664_CreepingPine_6m**: The wind blows along +X. Old pine that never got up: the trunk creeps 3.5 m along the ground, the pads rise from 0.9 to 2.2 m behind each other. almost 7 m long. On open rock and dunes where nothing else is higher than the knee; the player climbs over the bare end.
* **ORRA-1665_FlagSpruce_Skirt**: The wind blows along +X. Flag tree, 9.4 m high: boughs only on the sheltered side, bare stubs to the weather, but a full skirt below 0.6 m where the ground breaks the wind. 1394 needle twigs. Rows on a crest show the wind from far away.
* **ORRA-1666_FruitTree_StoneRing**: The wind blows along +X. Fruit tree behind its own half ring of dry stone, 1.25 m high, open to +X. The wind has cut the crown level with the wall top; behind it the leaves rise to 2.8 m. 70 fruits, all on the sheltered side. One ring per tree, in rows on an open slope.
* **ORRA-1667_StayedPollard_IronBand**: The wind blows along +X. Pollard of a street that lies open to the sea: trunk pushed over by 15 degrees, held by an iron band and a stay with a turnbuckle to a stone block 1.55 m upwind; all shoots stream one way. 4.7 m high. The stay has no collision, the block has.
* **ORRA-1668_ShornDropTree**: The wind blows along +X. Low tree shorn into a closed drop: 0.3 m high at the weather end, 3.1 m at the back, 7.5 m long. No trunk to be seen except from the lee side (+X), where one can crawl in. A dry sleeping place.
* **ORRA-1669_CombedSnag_SpiralGrain**: The wind blows along +X. Dead and polished by sand and salt: no bark, grain that turns round the trunk, every limb combed to the lee side, a window worn right through at 2.5 m (it is open to the light only as deep hollows from both sides, the core stays closed). 6.5 m high.
* **ORRA-1670_StreamingWillow**: The wind blows along +X. Willow on an open shore: trunk and crown lean out, the long twigs stream away at about 45 degrees instead of hanging. 5.6 m high, 7 m long. The streaming is modelled; let the wind material only tremble the tips.
* **ORRA-1671_LaidShrub_ThreeStools**: The wind blows along +X. Shore shrub that the wind lays down until it roots again: three stools in one line, 0.8, 1.3 and 1.8 m high, 4.2 m long. Chains of these make low walls at right angles to a beach. The hull is a low block.
* **ORRA-1672_KrummholzMat_4m**: The wind blows along +X. Conifer mat, 4.3 m long and 4 m wide, never higher than 0.7 m: a bleached dead edge on the weather side, live shoots behind it. Several behind each other make stripes on a pass. The low hull carries the player, who walks on it with a small step up.
* **ORRA-1673_ZigzagPaleTree**: The wind blows along +X. Pale tree with a trunk of three bends: each storm bent it, each quiet time it grew up again. 8.5 m high; the flat layers all hang on the lee side and rise by 8 degrees. Reads as a white zigzag against a dark slope.
* **ORRA-1674_OneWingTree**: The wind blows along +X. Sun and wind pull the same way on Bellmouth, and here it shows: one flat wing of leaves, 10 m long and barely 1.2 m thick, rises at 12 degrees from a short trunk. 2.9 m clear below it near the trunk, 4 m at the tip. Turn local +X to the sun.
* **ORRA-1675_StreamingFruitBranch**: The wind blows along +X. Branch of the wind-cut fruit tree ORRA-1666, 1.5 m long: narrow leaves all streaming one way, 14 small fruits tucked in below. Set it into the lee side of a crown or over a wall top.
* **ORRA-1676_SnappedOak_OnStump**: The wind blows along +X. Snapped at 1.4 m in a storm and never cleared: the trunk still rests on its splintered stump and comes to the ground 5 m further on. 9.7 m long. The player ducks or crawls under it beside the stump (1.1 m clear) or walks up its back.
* **ORRA-1677_CableRoots_Windward**: The wind blows along +X. Root crown whose soil has blown away: nine roots stretched like cables up to 5 m into the wind, a few short props behind. Stand a tree with a trunk radius of 0.30 to 0.37 m on it at (0.12, 0, 0.83), for example ORRA-1674 or 0161. Low roots at 0.1 to 0.5 m: the player steps over or on them.
* **ORRA-1678_RibbedStump_LeeFerns**: The wind blows along +X. Stump 0.85 m high: sand has carved the weather side into bare ribs, while shelf fungi, moss and three ferns live in a wedge 1.8 m long behind it. A wind arrow for players who look.
* **ORRA-1679_BowedBirch_Arch**: The wind blows along +X. Birch bowed into a half circle 5.3 m high; its thin top hangs down 4.7 m away with leaves to about 1.6 m above the ground. Over a path along local Y it makes a green gate, in a group it makes waves.
* **ORRA-1680_WedgeHedge_2m**: Here the wind blows ACROSS the module, along +Y. Wind-break hedge cut by the gale itself: 1.1 m high on the weather side (-Y), 2.4 m at the back, a row of stones at the foot. 2 m module along X. The slope throws the wind over a garden behind it. Leaves pass both ends by up to 0.15 m on purpose.
* **ORRA-2161_BankOak_WaterArm**: Bank edge at y = 0, water on the -Y side. Oak on a river bank: one arm as thick as a body lies 1.4 m above the bank top, reaches 4.6 m out over the water and turns up into a crown of its own. A swimmer's rope with a knot hangs from it. The arm carries the player (hulls).
* **ORRA-2162_ButtressOak_FloodLine**: Oak of the flood meadow, 9 m high: the foot stands on plank roots 1.2 m high, dry grass and twigs of the last flood still cling 1.0 to 1.35 m up, and the bark is darker below. Shows the player how high the river comes. Turn it freely.
* **ORRA-2163_DriftlogNursery**: Drift log 3.4 m long that a flood left behind; eight seedlings of oak and willow grow out of the rotten wood, 0.4 to 1.3 m high, their roots straddle the log. Wet meadows, gravel bars, upper beaches. The player steps over it.
* **ORRA-2164_StiltPine_TideEdge**: Pine at the top of a tidal inlet, 6.6 m high: the sea has taken the ground from under it and it stands 1.0 m clear on twelve stilt roots, weed below the tide line at 0.55 m. A child or a dog fits underneath, the player does not. Turn it freely.
* **ORRA-2165_BogSprucePair**: Two thin spruces, 7.5 and 5.7 m high, on one moss raft in a bog: the ground carries neither, so they tip apart into a V. Gappy, mossy boughs. Set several with different turns; the V reads well against the bright sky.
* **ORRA-2166_BasinFruitTree_Post**: Bank edge at y = 0, water on the -Y side. Fruit tree at a garden basin or canal, 3.5 m high: it leans to the open light over the water, and its longest bough rests in the fork of an oak post that stands in the basin (foot at z = -1.0 m, water about z = -0.4 m). Fruit drops into the water: put nets or a basket boat below.
* **ORRA-2167_CanalPollard_WallRoots**: Bank edge at y = 0, water on the -Y side. Canal pollard, 4.8 m high. Its roots have lifted and split the coping: four loose cap stones (2.7 m, they replace that length of the wall's own coping) and seven roots down to z = -1.2 m. Place y = 0 on the wall face; water about z = -0.6 m. Shoots nod over the canal, a boat 1.6 m high passes under.
* **ORRA-2168_SkimmingTree**: Bank edge at y = 0, water on the -Y side. Low tree that has laid itself over the water: 2.4 m high, its boughs skim the surface (z = -0.4 m) for 4 m and make a green cave with a water floor. A rowing boat (beam up to 1.6 m) hides under it when it comes in from the end. No leaf reaches deeper than about 0.5 m below the bank top.
* **ORRA-2169_DrownedSnag**: Tree killed when the water rose, 7 m high, bleached above and black with a mossy collar at the water line (z = 1.0 m above the bed). A big empty nest in the top fork. Groups of three to five of different height (scale 0.7 to 1.1, sink them) fill a mill pond.
* **ORRA-2170_LyingWillow_ShootRow**: Bank edge at y = 0, water on the -Y side. Willow that fell into the water and simply went on: from the lying trunk eight straight new stems stand up like a row of poplars, up to 4.7 m high. The trunk leads the player 4 m out over the water (0.7 m above the bank top at first, it dips under at about y = -4.5 m with water at z = -0.3 m). Root plate behind the edge.
* **ORRA-2171_RedRootThicket**: Bank edge at y = 0, water on the -Y side. Shore shrub, 3.6 m of bank covered and 1.8 m high, bends over the water. Under it hangs a curtain of fine brick-red water roots, 0.2 to 0.6 m long, that sway just under the surface (water about z = -0.3 m). Covers the joint between bank and water; fish and young birds belong here.
* **ORRA-2172_HangingConifer_WetRock**: Dwarf conifer that pours over a wet ledge like slow water: 2.4 m wide, hangs up to 2.7 m down the face and stands 0.4 m high on top. Put it beside a fall or spring (for example over ORRA-1653 or 2153). The green passes 0.05 to 0.6 m in front of the face; let the rock come up to y = -0.05 m at most.
* **ORRA-2173_KneeRootTree**: Pale tree of the wet woods, 7.6 m high: bottle foot 0.8 m wide and 23 root knees, 0.1 to 0.45 m high, up to 2.4 m away from the trunk. Knees over 0.22 m block the player, so the way through a group winds. Turn it freely.
* **ORRA-2174_LevelTrunk_OverWater**: Bank edge at y = 0, water on the -Y side. Light seeker of a shaded bank: the trunk leaves the bank at once and lies almost level, 1.2 m above the bank top, for 3.5 m; ferns grow along its back. The crown hangs 5 m out where the sun reaches the water. The trunk carries the player; the end of it is a good fishing seat.
* **ORRA-2175_DroopingFruitBough**: Heavy bough bent down by its load: 38 fruits, 1.9 m long, the tips hang 1.2 to 1.3 m lower than the root. Fix it to the water side of ORRA-2166 or over a garden wall so that the last leaves just touch the water; fruit up to 8 cm.
* **ORRA-2176_TrunkBridge**: Fallen trunk used as a bridge: 6.5 m long, rests 1.3 to 1.6 m on each bank, for a gap up to 3.4 m. Nine foot boards let into the top, four posts and a slack hand rope on the +Y side. The walking line is 0.3 m wide at z = 0.45 to 0.55 m; both ends need a step or a stone (ORRA-1121). Posts and rope have no collision.
* **ORRA-2177_RootWeir**: Living weir: the roots of two bank trees have grown through each other across a stream 2.4 m wide, stones and leaves have lodged behind them. Holds the upper water about 0.35 m higher (upper level z = -0.15, lower z = -0.5 m). A root seat on each side takes a trunk of 0.25 to 0.31 m radius (dark top is meant to be covered). The player can cross on it, bent low.
* **ORRA-2178_DrownedStump_SedgeIsland**: Stump of a drowned tree standing 0.5 m out of the water, now an island: sedge, ferns, shelf fungi and a young birch 1.0 m high. The nesting place of a pond. As stepping island: the player can stand on it (top about z = 0.5 m).
* **ORRA-2179_HummockBirch**: Crooked bog birch, two stems 4.4 and 3.2 m high, on its own moss hummock (2 m wide, 0.3 m high) with cotton-grass tufts. Hummocks 1 to 1.5 m apart make a stepping path through a bog; the player stands dry on each of them.
* **ORRA-2180_LivingWillowSpiling_2m**: Bank edge at y = 0, water on the -Y side. Bank protection made of living willow: ten rods 0.2 m apart, woven from 0.65 m below the bank top to 0.2 m above it, sprouting to about 2.2 m. 2 m module along X. Place the bank earth against its back up to z = 0. It also works as a low green screen between path and water. Leaves pass both ends by up to 0.2 m on purpose.
* **ORRA-2661_SplitCoastOak_OneArm**: Coast oak split to the root collar: the dead half lies on the ground on the -X side, the other half carries one arm with a full crown, 5.1 m high, 3 m out towards the sun (+X). The torn heartwood between them is open to the rain. Climbable up the lying half (hulls).
* **ORRA-2662_StagheadOak_CableBrace**: Very old oak that has pulled its crown in: two dead, grey antler limbs up to 9.5 m high, below them three small living crowns at 3.5 to 5.5 m. The fork is held by an iron rod with a turnbuckle between two bands; a rotten hollow on the -Y side 1.0 to 2.1 m up. Someone cares about this tree: put a bench under it.
* **ORRA-2663_GnawedSapling_Splint**: Young oak that goats keep eating: blunt bitten twigs, a break at 0.5 m healed in a splint of four sticks, a tie to a short stake. Three new shoots at the top carry its hope, to 1.7 m. No collision. Fits beside a pasture gate.
* **ORRA-2664_LivingStripPine**: Pine that is nine tenths dead: bleached, spiral-grained wood with bare antlers; one strip of bark as wide as two hands winds up the trunk and feeds a single green pad 2.6 m wide on the sun side (+X). 5.3 m high. Stands for a place that endures; use it once per region.
* **ORRA-2665_BrokenTopSpruce**: Spruce whose top broke off at 6 m; three side boughs have bent upwards and grow on like a candlestick, to 7.9 m. A bare window on one side where the falling top tore the boughs away; the brown top still lies at the foot (hull, 0.15 m high).
* **ORRA-2666_BoltedFruitTree**: Old fruit tree that split at the fork under a heavy crop: an iron bolt with square plates holds the halves, a timber prop carries the right one. Gappy crown with dead tips, 3.6 m high, 34 fruits. Cared for, therefore near a house.
* **ORRA-2667_StoneFilledPollard**: Street tree cut every few years, 4.6 m high: three of its six heads still shoot, three are dead with shelf fungi. The rotten slit in the trunk (-Y side, 0.4 to 1.4 m up) has been walled up with small limestones, and the bark has closed round them. Mix one into every row of ORRA-0667 or 0167.
* **ORRA-2668_LostLimbTree**: Round village tree, 4.4 m high, that lost one main limb in the last storm: a pale tear 1 m long down the trunk, a gap of a quarter in the crown on the -X side, and the limb with brown leaves still lying there, 3.6 m long. A fresh event: move it away later by swapping to ORRA-0668 or 0168.
* **ORRA-2669_SnagWithLastShoot**: Hollow, dead trunk, 5.4 m high, two woodpecker holes at 2.9 and 3.9 m, ivy round two thirds of it up to 3.9 m. One branch as thick as an arm is alive and carries a small oak crown on the sun side (+X). For edges of old woods; birds and bats belong in it.
* **ORRA-2670_WillowShell**: Old willow of which only half a pipe of trunk is left, open to -Y: 1.1 m wide, 2.3 m high, wood 0.1 m thick. Three limbs grow on from its rim, 5 m high with a thin curtain. One person can stand inside (0.7 m clear, half open): shelter, letter box, hiding place.
* **ORRA-2671_BrokenShrub_NewShoots**: Wetland shrub broken by ice, flood or a landing boat: eleven snapped stems lie outwards in a ring of 3 m, fourteen fresh shoots stand up to 1.2 m in the middle. Tells that something heavy came this way and that it was a year ago. No collision.
* **ORRA-2672_HalfBrownConifer**: Low hill conifer, 3 m wide and 0.9 m high. The half towards -X is dead: bare grey twigs, some brown needles, a brown litter on the ground. Drought or salt. Turn it freely; two or three of them beside a dry spring (ORRA-2153) explain each other.
* **ORRA-2673_WoundedPaleTree**: Pale tree, 8.9 m high, with its bark stripped in three places up to 2.4 m, as animals or people in need do; thick healed edges round bare wood. Thin crown with one empty side. It lives. Several in one place tell of a hungry season.
* **ORRA-2674_SecondCrownTree**: Light seeker whose heavy crown broke off: it hangs grey and bare from the torn end of the trunk down to the ground at x = 4.1 m, while a young crown, 6.4 m high, stands on the knee. Turn local +X to the sun. The hanging part makes a low gate; between trunk and wreck 1.8 m clear at x = 2.4 m.
* **ORRA-2675_TornFruitTwig**: Fruit twig torn half off: the stub is green, the end hangs by a strip of bark with withered leaves and 3 shrivelled fruits. For crowns after a storm (ORRA-2666, 2668) and wherever somebody climbed.
* **ORRA-2676_FallenTree_StillGreen**: Tree blown over in some earlier winter, root plate 2 m high standing on edge; half the roots still hold, so its branches have turned upwards and are in full leaf, 3.9 m high, 8.5 m long. Not dead wood: nobody has cut it. The player passes behind the plate, or climbs on the trunk (0.9 m).
* **ORRA-2677_WornPathRoots**: Root net across a much used path: on the path the bark is worn off and the wood polished flat, never more than 0.07 m high (easy walking), two roots have been sawn through. Stand a tree with a trunk radius of 0.28 to 0.34 m on the seat at (0, 0.98, 0.42), for example ORRA-2668 or 0161.
* **ORRA-2678_LivingRimStump**: Stump 0.55 m high, sawn a few years ago and cracked by drying. On the sun side a rim of new bark rolls over the cut and sixteen shoots stand up to 1.8 m; on the shaded side shelf fungi have moved in. Seat height: a place to rest.
* **ORRA-2679_HangingTopBirch**: Birch whose top snapped at 4.7 m: it hangs head down beside the trunk to 0.9 m above the ground with dry leaves, five side boughs go on growing to 6.4 m. Thick hoof fungi on the trunk (-Y side) show why it broke. For wet wood edges; one among ORRA-0179 and 1179.
* **ORRA-2680_GappyHedge_Wattle_2m**: Hedge module with a dead gap 0.95 m wide, closed on the -Y side with a woven hurdle 1.1 m high; between the dead stumps five new shoots come up. 2 m along X, joins ORRA-0680, 0180 and itself. Leaves pass both ends by up to 0.15 m on purpose. Take one in ten modules.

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
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 43 passed clean, 17 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1663_BentSapling_PegRope: normals: 0 zero-length/non-finite, 1.25% of corners oppose their face
* ORRA-1667_StayedPollard_IronBand: normals: 0 zero-length/non-finite, 1.28% of corners oppose their face
* ORRA-1668_ShornDropTree: normals: 0 zero-length/non-finite, 1.13% of corners oppose their face
* ORRA-1671_LaidShrub_ThreeStools: normals: 0 zero-length/non-finite, 2.38% of corners oppose their face
* ORRA-1673_ZigzagPaleTree: normals: 0 zero-length/non-finite, 1.42% of corners oppose their face
* ORRA-1674_OneWingTree: normals: 0 zero-length/non-finite, 1.62% of corners oppose their face
* ORRA-1675_StreamingFruitBranch: uv_area: 140 of 10864 triangles (1.29%) have no UV area
* ORRA-1680_WedgeHedge_2m: normals: 0 zero-length/non-finite, 1.08% of corners oppose their face
* ORRA-2161_BankOak_WaterArm: normals: 0 zero-length/non-finite, 1.51% of corners oppose their face
* ORRA-2167_CanalPollard_WallRoots: normals: 0 zero-length/non-finite, 2.31% of corners oppose their face
* ORRA-2168_SkimmingTree: normals: 0 zero-length/non-finite, 1.23% of corners oppose their face
* ORRA-2175_DroopingFruitBough: uv_area: 380 of 26924 triangles (1.41%) have no UV area
* ORRA-2179_HummockBirch: normals: 0 zero-length/non-finite, 1.03% of corners oppose their face
* ORRA-2662_StagheadOak_CableBrace: normals: 0 zero-length/non-finite, 1.39% of corners oppose their face
* ORRA-2666_BoltedFruitTree: normals: 0 zero-length/non-finite, 1.56% of corners oppose their face
* ORRA-2675_TornFruitTwig: uv_area: 30 of 3584 triangles (0.84%) have no UV area
* ORRA-2676_FallenTree_StillGreen: normals: 0 zero-length/non-finite, 1.99% of corners oppose their face

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water,
walls and paving are stand-ins, the grass and ferns between the trees are from Batch_007 and some filler trees from Batch_030.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 60 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest (`validation/`): 60 files, no failure; 17 files carry a notice (normals (14), uv area (3))
* **Faces:** 60 of 60 meshes have no surface that is turned inside out. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.
* **Ends of the hedge modules:** leaves pass both ends by up to 0.2 m on purpose; stems and rods do not have to meet.

## Known weak points
* **No plant has been seen in Unreal.** Thousands of loose leaves under Nanite are the largest cost risk: test `2162` once, then a row of ten `1665`, before filling a map.
* **Heavy trees:** `2162_ButtressOak_FloodLine` 148,995, `1662_HalfCrownOak_StubSide` 141,575, `1668_ShornDropTree` 120,055, `2168_SkimmingTree` 115,821, `1661_WaveOak_PathArch` 113,207, `1666_FruitTree_StoneRing` 104,850, `2161_BankOak_WaterArm` 103,991, `2662_StagheadOak_CableBrace` 102,181, `2174_LevelTrunk_OverWater` 100,958
* **Leaves are a little larger than in nature**, so fewer are needed. Next to the lowest branches this shows.
* **The barks have no height map.** Close-ups rely on the normal map.
* **Climbing:** the player can stand on the trunks and arms of `2161`, `2170`, `2174`, `2176`, `2661` and `2676` because of their collision hulls. Whether that is wanted is a decision for the map.
* **`2176`** is a walking line only 0.3 m wide on a round trunk. The hulls follow the trunk, not the foot boards; test it with the player capsule.
* **`2670`** can be entered; `2662` and `2669` have openings that only look deep.
* **Fruit** on `1666`, `1675`, `2166`, `2175` and `2666` is the neutral red and yellow fruit of Batch_007. If Orra has a named fruit, only the atlas cell changes.
* **Animals named in the notes** (goats at `2663`, birds, fish) are suggestions, no story facts.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2177_RootWeir`: the open root ends above the bank are closed. Origin, size, connection points, collision and material names are unchanged.
* `2670_WillowShell`: the torn rims of the hollow trunk faced the wrong way, so in the engine the edge of the shell would have been invisible from outside. They face outwards now. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2176_TrunkBridge` and `2164_StiltPine_TideEdge`: the foot of the trunk is closed. Origin, size, connection points, collision and material names are unchanged.
* `2164_StiltPine_TideEdge`: the weed now hangs on the roots; before, part of it stood in the air between them. Origin, size, connection points, collision and material names are unchanged.
