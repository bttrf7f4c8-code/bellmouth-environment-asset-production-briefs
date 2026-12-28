# Batch_030 - Trees and woody vegetation: young and old forms

Catalog rows **ORRA-0661 to ORRA-0680** (variant V2, young or compact form) and **ORRA-1161 to ORRA-1180** (variant V3, old broad-branching form): 40 plants.
They are the young and the old sister of every tree in Batch_007 (`ORRA-0161` to `0180`).

None is a scaled copy. Every skeleton was grown again with its own trunk, its own crown shape and its own story: planted, staked, trained on wires, cut to the ground and sprouting again;
or hollow, propped, lying on one arm, split by its own weight. Bark, leaves and the shared leaf atlas are those of Batch_007, so the sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
* **The light comes from one side, always.** Trees that react to it (`0661`, `0674`, `1161`, `1174`, `1164`) lean along local +X. Turn +X towards the fixed sun, and vary the yaw by no more than about 20 degrees.
  All other trees can be turned freely.
* **Pivot** at the middle of the trunk on the ground, stem about 0.3 m deeper. Exceptions are in the asset table: hedges (start of the 2 m module), twig and bough (cut end), lying trunks (middle).
* **Wind** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The material recipe is in `UNREAL_IMPORT.md`.
* **Collision:** trunks and heavy limbs only. Leaves, twigs and hanging curtains never block.

## Where they belong
| Place | Young or compact | Old or broad |
|---|---|---|
| Cliff edge, headland | `0661` low wedge, `0664` dune pine, `0672` cushion | `1161` lying oak, `1164` rock pine, `1172` creeping conifer |
| Garden, orchard, yard | `0663` planted oak in a woven guard, `0666` espalier on wires, `0680` low hedge | `1163` low-forked oak, `1166` fruit tree on props |
| Street, square | `0667` staked street tree, `0668` three-stem umbrella | `1167` giant pollard, `1168` meeting tree, 13 m roof of leaves |
| River bank | `0670` upright willow, `0671` silt willow, `0677` hanging roots | `1170` split willow with a room under it, `1171` thicket of 27 stems, `1177` stilt roots |
| Wood, slope | `0665` cone spruce, `0673` twin trunk, `0679` three-stem birch | `1165` ridge spruce with two tops, `1173` seven layers, `1179` hanging birch |
| Open field | `0662` slim oak, `0674` light seeker | `1162` hollow giant oak, `1174` propped light seeker, `1180` laid hedge |
| Dead wood | `0669` snapped trunk with nest hole, `0676` broken pale trunk, `0678` coppice stump | `1169` forked dead giant, `1176` uprooted giant, `1178` hollow stump |

One old tree is a landmark: use each V3 tree once per district and fill up with the young ones and Batch_007.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0661_LowWindOak | primary | 2.99 x 2.28 x 1.94 | one-off | 30,828 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0662_SlimYoungOak | primary | 3.61 x 3.49 x 6.79 | one-off | 50,599 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0663_PlantedOak_WovenGuard | primary | 0.65 x 0.64 x 1.59 | one-off | 14,280 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0664_DunePine_GreenToGround | primary | 2.1 x 1.81 x 3.2 | one-off | 26,067 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0665_ConeSpruce_4m | primary | 2.1 x 2.16 x 4.35 | one-off | 42,180 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0666_EspalierFruit_FourTiers | primary | 4.06 x 0.46 x 2.61 | one-off | 21,353 | 1 | foot of the stem at ground level; the frame runs along X, fruit side is -Y |
| ORRA-0667_StakedStreetTree | primary | 1.9 x 1.65 x 4.13 | one-off | 6,939 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0668_ThreeStemUmbrella | primary | 4.64 x 4.43 x 3.13 | one-off | 51,648 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0669_SnappedTrunk_NestHole | primary | 1.47 x 1.61 x 3.44 | one-off | 6,436 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0670_UprightWillow | primary | 2.86 x 2.5 x 4.1 | one-off | 27,625 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0671_SiltWillow_SixStems | primary | 1.2 x 1.24 x 1.41 | one-off | 5,833 | 0 | centre of the root stool at ground level |
| ORRA-0672_CushionConifer | primary | 0.9 x 0.83 x 0.65 | one-off | 24,541 | 1 | centre of the plant at ground level |
| ORRA-0673_TwinPaleTree | primary | 2.99 x 2.73 x 5.27 | one-off | 41,982 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0674_LightSeeker_SlimTrunk | primary | 3.01 x 2.52 x 4.23 | one-off | 32,953 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0675_FruitSpur_FiveFruits | primary | 0.65 x 0.42 x 0.46 | one-off | 2,369 | 0 | cut end of the twig, +X = growing direction; the fruit hangs 0.4 m lower |
| ORRA-0676_PaleTrunk_BrokenInTwo | primary | 4.54 x 0.87 x 0.71 | one-off | 5,595 | 3 | middle of the thicker piece's end at ground level, trunk lies along X |
| ORRA-0677_BankRoots_Hanging | primary | 2.98 x 0.99 x 1.76 | one-off | 6,603 | 9 | edge of the bank: ground level z = 0, bank face y = 0 looks to -Y |
| ORRA-0678_CoppiceStump_NewShoots | primary | 1.55 x 1.21 x 1.86 | one-off | 10,086 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0679_ThreeStemBirch | primary | 2.61 x 2.56 x 5.68 | one-off | 29,532 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0680_LowGardenHedge_2m | primary | 2.14 x 0.67 x 1.04 | 2 x 0 x 0 | 28,340 | 1 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-1161_LyingCoastOak | primary | 9.83 x 8.41 x 6.19 | one-off | 122,607 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1162_HollowGiantOak | primary | 15.35 x 14.18 x 12.06 | one-off | 202,791 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1163_OpenGrownOak_LowFork | primary | 3.53 x 3.05 x 4.61 | one-off | 67,645 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1164_RockPine_EightPads | primary | 10.84 x 7.7 x 10.92 | one-off | 101,620 | 10 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1165_RidgeSpruce_TwoTops | primary | 6.05 x 5.79 x 16.3 | one-off | 110,962 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1166_OldFruitTree_TimberProps | primary | 6.62 x 6.04 x 5.04 | one-off | 89,221 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1167_GiantKnuckleTree | primary | 7.2 x 6.45 x 7.22 | one-off | 46,554 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1168_MeetingTree_FlatRoof | primary | 13.88 x 12.59 x 5.22 | one-off | 148,618 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1169_ForkedDeadGiant | primary | 6.54 x 4.65 x 9.73 | one-off | 23,565 | 11 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1170_SplitWillow_LeafRoom | primary | 8.76 x 8.38 x 8.1 | one-off | 135,990 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1171_ThicketRing_27Stems | primary | 4.4 x 4.45 x 3.8 | one-off | 73,966 | 1 | centre of the root stool at ground level |
| ORRA-1172_CreepingConifer_DeadArms | primary | 3.82 x 3.55 x 1.87 | one-off | 69,270 | 1 | centre of the root stool at ground level |
| ORRA-1173_SevenLayerPaleTree | primary | 8.23 x 8.61 x 13.5 | one-off | 78,254 | 11 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1174_ProppedLightSeeker | primary | 11.04 x 8.7 x 8.81 | one-off | 138,646 | 8 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1175_BroadFruitBough | primary | 2.94 x 2.63 x 0.71 | one-off | 14,356 | 0 | cut end of the bough, +X = growing direction |
| ORRA-1176_UprootedGiant | primary | 11.65 x 3.36 x 3.05 | one-off | 33,419 | 7 | middle of the trunk at ground level, trunk lies along X, root plate at the -X end |
| ORRA-1177_StiltRoots_1m5 | primary | 8.81 x 8.94 x 1.83 | one-off | 30,508 | 34 | centre of the root crown at ground level; the trunk seat is 1.5 m above it |
| ORRA-1178_HollowStump_Ferns | primary | 3.31 x 3.26 x 1.5 | one-off | 29,298 | 8 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1179_TwinHangingBirch | primary | 6.78 x 5.51 x 12.8 | one-off | 82,897 | 17 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-1180_LaidFieldHedge_2m | primary | 2.41 x 2.12 x 3.83 | 2 x 0 x 0 | 70,057 | 1 | centre line of the hedge at ground level, start of the 2 m module |

### Notes per asset

* **ORRA-0661_LowWindOak**: Ten to fifteen years old, 1.9 m high and 3 m long: the wind (it blows along +X) already presses it flat. Players look over it; it hides feet, not heads. Put it in front of ORRA-0161 so that the row climbs away from the sea.
* **ORRA-0662_SlimYoungOak**: The same oak as ORRA-0162 at about thirty years: egg-shaped crown 3.1 m wide, 6.2 m high, clear stem to 1.8 m. Fits a street 5 m wide or the edge of a small square.
* **ORRA-0663_PlantedOak_WovenGuard**: Newly planted oak, 1.2 m high, in a woven willow guard (0.62 m across) and tied to a stake. For gardens, tree pits and young plantings; says that somebody looks after the place. The guard blocks the player's feet.
* **ORRA-0664_DunePine_GreenToGround**: 2.9 m high, green almost to the ground, trunk already bent twice. First plant on dunes and rock shelves; three to five together make a wind break for a hut.
* **ORRA-0665_ConeSpruce_4m**: 4.2 m high, a full cone from 0.2 m above the ground, 2 m wide at the foot. 1126 needle twigs. Pairs beside a door, rows as a screen.
* **ORRA-0666_EspalierFruit_FourTiers**: Compact form of an orchard tree: trained flat on four wires between two stakes, 3 m wide, 2.1 m high, only 0.45 m deep, 34 fruits. Stands 0.25 m in front of a sunny garden wall or free as a fruit fence; frames join post to post every 2.92 m.
* **ORRA-0667_StakedStreetTree**: Street tree in its first years: one cut head at 2.5 m, seventeen shoots, held by two stakes, a cross bar and rope. 3.5 m high, crown 1.9 m wide. Needs a tree pit of 0.8 m with room for the stakes (0.7 m along X).
* **ORRA-0668_ThreeStemUmbrella**: Three stems from one root, one flat crown 4.5 m across and only 2.6 m high. Grown people duck under it, children do not. For small yards, over a bench, on low garden walls.
* **ORRA-0669_SnappedTrunk_NestHole**: Short dead trunk, 3 m with its splinters: snapped off by a storm, nest hole at 1.45 m on the -Y side, one long bare branch, four shelf fungi. Beside paths and in hedges, where ORRA-0169 would be too tall.
* **ORRA-0670_UprightWillow**: Upright young willow, 3.9 m high, curtain 2.6 m wide that ends 0.4 to 1.0 m above the ground. Grows from a cut stake: put it in rows along a ditch or a quay basin.
* **ORRA-0671_SiltWillow_SixStems**: Six thin stems, 1.1 m high, with river grass at the foot. First growth on new silt banks. Sink it up to 0.1 m. No collision.
* **ORRA-0672_CushionConifer**: Tight cushion 0.5 m high and 0.8 m wide, blue-green. Rock gardens, roof edges, cracks in stone. Turn it freely: no two sides are alike.
* **ORRA-0673_TwinPaleTree**: Two pale stems from one root, 5.2 and 3.8 m high, leaves in flat layers. Understorey tree for the dark side of hills and for lanes that never get sun.
* **ORRA-0674_LightSeeker_SlimTrunk**: Turn local +X to the fixed sun. 3.9 m high; the whole crown hangs 2.5 m out on the light side, the back is a bare mossy stem. On house corners and at the mouth of a dark lane.
* **ORRA-0675_FruitSpur_FiveFruits**: Short hanging twig with a cluster of five fruits. Fills the lower rim of ORRA-0166, hangs over garden walls, lies in a basket. The larger 1.5 m branch is ORRA-0175.
* **ORRA-0676_PaleTrunk_BrokenInTwo**: Thin pale trunk, 4.3 m long, snapped over a stone into two pieces. 0.25 m high: the player steps over it without a jump. The thick log is ORRA-0176.
* **ORRA-0677_BankRoots_Hanging**: One-sided roots for the edge of a bank, 2 m wide: nine roots cross the top soil and hang up to 1.3 m down the face. Stand a tree with a trunk radius of 0.15 to 0.20 m on the crown 0.55 m behind the edge (its dark top is meant to be covered). Open ground all round: ORRA-0177.
* **ORRA-0678_CoppiceStump_NewShoots**: Cut close to the ground (0.24 m) and sprouting again: nineteen new shoots up to 1.6 m high. For coppice woods and cleared plots. Only the stump blocks the player.
* **ORRA-0679_ThreeStemBirch**: Three thin stems from one root that lean apart, 5.3 m high. Very open: use it where the far shore must stay visible. Trunks 7 to 9 cm.
* **ORRA-0680_LowGardenHedge_2m**: Clipped garden hedge, 2 m module along X, 0.88 m high, 0.55 m deep, small leaves, flat top. Edges beds and front gardens; the player can jump it. Joins the taller ORRA-0180 behind a gate post.
* **ORRA-1161_LyingCoastOak**: Very old wind-shaped oak, 9 m long and 5 m high: the wind blows along +X. One heavy limb lies on the ground at x = 4 to 5.5 m, y = -2.5 m and can be sat on. A place mark on an open headland: one per map section, not a filler.
* **ORRA-1162_HollowGiantOak**: Oak of many hundred years: trunk 1.7 m thick with a rotten hole at the foot (on the -Y side), crown 15 m wide, 11 m high to the leaves, dead grey branches above them. One in the whole town, on its own ground. ORRA-0162 is the same kind in its prime.
* **ORRA-1163_OpenGrownOak_LowFork**: Young oak that grew in the open: forks at 1 m, crown 3.4 m wide and 4.3 m high with real lobed leaves for close views. Next step after ORRA-0163; one or two at a field gate.
* **ORRA-1164_RockPine_EightPads**: Old pine with an open crown of eight flat pads, 10 m across and 10 m high, roots standing free of the washed-out ground. Trunk bends twice; the lowest pads start at 4.8 m. Above the harbour, on rock shelves, beside the pump house.
* **ORRA-1165_RidgeSpruce_TwoTops**: 16 m high with a second top from 9 m, lower boughs 5.5 m across and touching the ground, grey beard lichen. 2387 needle twigs. Behind the last houses and on the ridge: it stands above the roofs.
* **ORRA-1166_OldFruitTree_TimberProps**: Old fruit tree that leans towards +X: knotted trunk 0.55 m thick with a hollow, crown 6.6 m wide, 4.5 m high, two heavy limbs held up by forked timber props, 120 fruits and 17 windfalls. The middle of a farm yard or an old garden.
* **ORRA-1167_GiantKnuckleTree**: Street tree pruned for a hundred years and then left for eight: trunk 1 m thick, six huge knuckles, straight poles up to 3 m long. 7 m high, crown 6 m wide. For the main square; give it 1.6 m of open ground. The regular street tree is ORRA-0167.
* **ORRA-1168_MeetingTree_FlatRoof**: Meeting tree: flat roof of leaves 13 m across, only 4.8 m high, trunk over 1 m thick, long limbs on timber props. Benches fit under it (clear height 1.7 m near the trunk). Needs a square of at least 15 m.
* **ORRA-1169_ForkedDeadGiant**: Dead giant, 9 m high: trunk 1.3 m thick with an opening at the foot on the -Y side (a child fits in; the hull closes it, change the hull if the player should enter), two forked grey limbs. No leaves. Seen against the low sun it is a landmark.
* **ORRA-1170_SplitWillow_LeafRoom**: Old willow that split low into several heavy limbs: trunk 1.3 m thick, crown 9 m across, 7.5 m high, curtain down to 0.5 to 1.5 m above the ground on all sides. A room of its own at a pond or river bend; the player walks in through the hanging twigs.
* **ORRA-1171_ThicketRing_27Stems**: Old thicket of 27 stems on a 1.5 m stool, 3.6 m high and 4.5 m wide. Makes the wall of a wet path. The stool blocks the player, the outer stems do not.
* **ORRA-1172_CreepingConifer_DeadArms**: Old creeping conifer, 3.8 m wide and 1.7 m high, grown round three stones, with two bleached dead arms. For the upper hillside; up to 25 degrees of slope if it is sunk 0.15 m.
* **ORRA-1173_SevenLayerPaleTree**: 13.5 m high, seven broad flat layers up to 7.5 m across, thick white trunk with old branch scars. Stands behind buildings on the dark side: the bark catches what little sky light there is.
* **ORRA-1174_ProppedLightSeeker**: Turn local +X to the fixed sun. Old tree, 8.3 m high, that leans and reaches 9.5 m towards the light, held by one timber prop; the dark side is all moss and dead stubs. Over a street mouth or a terrace wall.
* **ORRA-1175_BroadFruitBough**: Broad bough 2.9 m long with four side arms and 79 fruits. Push the cut end into the trunk of ORRA-0166 or 1166, or let it lean over a wall 2.5 m high. The single branch is ORRA-0175.
* **ORRA-1176_UprootedGiant**: Uprooted giant, 11.5 m long: root plate 3 m high at the -X end, trunk 1.1 m thick, moss, shelf fungi and four young trees on its back. Closes a path; the player walks round it or over it at the thin end (0.7 m high). The short log is ORRA-0176.
* **ORRA-1177_StiltRoots_1m5**: Stilt roots of an old tree whose ground has washed away: crown 1.5 m above the soil, ten roots up to 0.4 m thick, 9 m across. Stand ORRA-1162 or 0162 on it with z = 1.45 m (seat radius 0.6 m, dark top is meant to be covered). A place to hide a chest or a child.
* **ORRA-1178_HollowStump_Ferns**: Rotten stump 1.6 m across, torn rim 0.5 to 1.1 m high, hollow with three ferns. The hull is a ring of eight pieces, so small things can lie inside. The fresh cut one is ORRA-0178.
* **ORRA-1179_TwinHangingBirch**: Two old stems from one root that lean apart, 12.5 m high, crown 6 m wide with long hanging twigs. Still open enough for the low sun to shine through. Single, on a rise.
* **ORRA-1180_LaidFieldHedge_2m**: Old field hedge, 2 m module along X, 3 to 3.6 m high, 1.9 m deep: thick stems once cut half through and laid over, bare to 0.6 m, long uncut shoots on top. Full wind break and screen. Leaves pass both ends by up to 0.2 m on purpose. Joins ORRA-0180 at a gate post.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 27 passed clean, 13 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0661_LowWindOak: normals: 0 zero-length/non-finite, 1.16% of corners oppose their face
* ORRA-0662_SlimYoungOak: normals: 0 zero-length/non-finite, 1.22% of corners oppose their face
* ORRA-0666_EspalierFruit_FourTiers: uv_area: 136 of 21353 triangles (0.64%) have no UV area
* ORRA-0667_StakedStreetTree: normals: 0 zero-length/non-finite, 1.15% of corners oppose their face
* ORRA-0670_UprightWillow: normals: 0 zero-length/non-finite, 1.88% of corners oppose their face
* ORRA-0671_SiltWillow_SixStems: normals: 0 zero-length/non-finite, 2.00% of corners oppose their face
* ORRA-0673_TwinPaleTree: normals: 0 zero-length/non-finite, 1.03% of corners oppose their face
* ORRA-0675_FruitSpur_FiveFruits: uv_area: 75 of 2369 triangles (3.17%) have no UV area
* ORRA-1166_OldFruitTree_TimberProps: uv_area: 548 of 89221 triangles (0.61%) have no UV area
* ORRA-1167_GiantKnuckleTree: normals: 0 zero-length/non-finite, 2.53% of corners oppose their face
* ORRA-1171_ThicketRing_27Stems: normals: 0 zero-length/non-finite, 1.43% of corners oppose their face
* ORRA-1174_ProppedLightSeeker: normals: 0 zero-length/non-finite, 1.02% of corners oppose their face
* ORRA-1175_BroadFruitBough: uv_area: 316 of 14356 triangles (2.20%) have no UV area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water,
walls and paving are stand-ins, and the grass and ferns between the trees are from Batch_007.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest (`validation/`).
* **Faces:** trunks, stakes and stones were checked for surfaces that are turned inside out. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.

## Decisions for the project
* **Fruit** on `0666`, `0675`, `1166` and `1175` is a neutral red and yellow fruit. If Orra has a named fruit, only the atlas cell changes.
* **`1168`** is called a meeting tree because of its shape. It has no story meaning until the project gives it one.

## Known weak points
* **No plant has been seen in Unreal.** Thousands of loose leaves under Nanite are the largest cost risk: test one `1162`, then a group of ten young trees, before filling a map.
* **Heavy trees:** `1162` has about 203,000 triangles, `1168` 149,000, `1174` 139,000, `1170` 136,000, `1161` 123,000. They are single landmarks, not forest trees.
* **Leaves are a little larger than in nature**, so fewer are needed. Next to the lowest branches this shows.
* **The barks have no height map.** Close-ups rely on the normal map.
* **Climbing:** the player can stand on the trunks of `1161` and `1176` because of their collision hulls. Whether that is wanted is a decision for the map.
* **`1178` and `1169`** have openings that look as if one could crawl in; the hulls close them.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1178_HollowStump_Ferns`: the roots now begin in the wood of the stump; before, their open ends stood in the hollow. Origin, size, connection points, collision and material names are unchanged.
