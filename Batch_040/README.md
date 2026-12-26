# Batch_040 - Local wildlife: young animals and small specimens, full-grown animals and large specimens

Catalog rows **ORRA-0921 to ORRA-0940** (variant V2, smaller young individual or nest specimen) and **ORRA-1421 to ORRA-1440** (variant V3, larger mature individual or specimen): 40 assets and
10 companion pieces. They are the young and the old relatives of the animals in Batch_017 (`ORRA-0421` to `0440`).

**None is a scaled copy.** Every animal was built again from its own joints in its own pose: a kid has long legs and a short muzzle, a cub sits, the old fox lies on its elbows, the shorebird sleeps on
one leg. Only the coat pattern is taken over from the first set, so that a family still looks like a family. Shells, nests and burrows are other shapes and other arrangements, not other sizes.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for the animals
* **They are still models.** One pose, closed mesh, no bones, no weights, no animation. `rig_joints.json` holds suggested joint positions (metres, left side) as a help for a rigger. It is not a rig, and these poses are not neutral: for a rig, start from the neutral animals of Batch_017.
* **They look along +X** (Unreal: +X). The pivot is between the feet at ground level unless the table says otherwise: fish turn round their own centre, songbirds sit on z = 0, the fresh butterfly hangs from z = 0.
* **They are our own animals.** They stay close to real anatomy, but none is a copy of a certain species, scan or bought model.
* **Fur, down and feathers are cards and texture.** Closer than about 2 m the coats look smooth between the cards.

## Pairs at a glance
| Row | Young or small (V2) | Full-grown or large (V3) |
|---|---|---|
| 21 Shorebird | chick, two days old | asleep on one leg |
| 22 Marsh bird | just out of the nest, neck drawn in | stalking, one foot lifted, 1.08 m |
| 23 River duck | duckling | drake standing ashore |
| 24 Songbird | fledgling on a twig | singing on a branch |
| 25 Moth | wings folded like a roof, 2.8 cm | span 18 cm, eye spots |
| 26 Butterfly | fresh from the chrysalis, hanging | basking, worn wings, span 21 cm |
| 27 Dragonfly | pale, on a reed above its larva skin | on a stick tip, wings drawn forward |
| 28 Crab | pressed to the ground, 6 cm | claws up, barnacles, shell 19 cm wide |
| 29 River fish | 13 cm, bars, bent | 0.67 m, hooked jaw, torn fins |
| 30 School | cloud of 64 fry | bow of 46 fish of 18 cm |
| 31 Snail shells | seventeen tiny ones round a pebble | three as large as a fist |
| 32 Lizard | hatchling, banded | basking, crest, 0.65 m |
| 33 Hare | leveret in its form | standing on its hind legs |
| 34 Fox | cub sitting | winter coat, lying |
| 35 Goat | kid | billy with long horns |
| 36 Pack animal | foal | large, at rest; saddle as companion |
| 37 Anemones | thirteen young ones on a stone | one old one, 22 cm |
| 38 Clams | seven small ones | one with broad ribs, 24 cm |
| 39 Nest | cup in a fork with hatchlings | stick nest, 1 m wide |
| 40 Burrow | hole under a stone, 0.6 m | bank with two entrances, 3.2 m |

## LOD advice
| Use | Setting |
|---|---|
| Standing still as scenery | Nanite on, cards keep area (`Preserve Area`) |
| Rigged later (skeletal mesh) | LOD1 50 %, LOD2 22 %, LOD3 8 % at screen sizes 0.35, 0.15, 0.05 |
| Birds, hares and cubs beyond 60 m | hide them |
| Schools `0930` and `1430` | instance `ORRA-0930_Fry_Single` or `ORRA-1430_ShoalFish_Single` and move them in the material (UV2: x = swing of the tail, y = phase) |
| Insects, small crab, shells, clams | cull at 15 m |

The percentages are a starting point, not a measurement.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0921_ShorebirdChick | primary | 0.09 x 0.06 x 0.09 | one-off | 29,868 | 1 | between the feet at ground level, looking along +X |
| ORRA-0922_MarshBird_Young | primary | 0.33 x 0.13 x 0.52 | one-off | 31,864 | 1 | between the feet at ground level, looking along +X |
| ORRA-0923_Duckling | primary | 0.17 x 0.09 x 0.1 | one-off | 34,654 | 1 | under the body, looking along +X; on water, sink the model by 1.8 cm |
| ORRA-0924_Fledgling | primary | 0.12 x 0.22 x 0.11 | one-off | 25,003 | 1 | top of the twig between the feet, looking along +X |
| ORRA-0925_Moth_RoofWinged | primary | 0.03 x 0.02 x 0.01 | one-off | 9,836 | 1 | under the body on the surface it sits on, looking along +X |
| ORRA-0926_Butterfly_FreshFromChrysalis | primary | 0.08 x 0.18 x 0.12 | one-off | 12,689 | 1 | point on the twig from which the chrysalis hangs |
| ORRA-0927_Dragonfly_FreshOnReed | primary | 0.09 x 0.12 x 0.26 | one-off | 11,300 | 1 | foot of the reed |
| ORRA-0928_CoastalCrab_Young | primary | 0.06 x 0.06 x 0.02 | one-off | 21,352 | 1 | under the body on the ground, looking along +X (it walks along Y) |
| ORRA-0929_RiverFish_Young | primary | 0.13 x 0.04 x 0.04 | one-off | 10,712 | 1 | centre of the body, looking along +X |
| ORRA-0930_FrySchool | primary | 0.42 x 0.29 x 0.15 | one-off | 62,208 | 1 | centre of the school, swimming along +X |
| ORRA-0931_SnailShells_Tiny | primary | 0.09 x 0.09 x 0.02 | one-off | 39,834 | 1 | centre of the group on the ground |
| ORRA-0932_Lizard_Hatchling | primary | 0.13 x 0.07 x 0.03 | one-off | 28,356 | 1 | between the feet at ground level, looking along +X |
| ORRA-0933_Leveret | primary | 0.26 x 0.16 x 0.13 | one-off | 43,768 | 1 | between the feet at ground level, looking along +X |
| ORRA-0934_FoxCub_Sitting | primary | 0.36 x 0.26 x 0.39 | one-off | 59,176 | 1 | between the feet at ground level, looking along +X |
| ORRA-0935_GoatKid | primary | 0.57 x 0.19 x 0.59 | one-off | 46,680 | 1 | between the feet at ground level, looking along +X |
| ORRA-0936_PackAnimal_Foal | primary | 1.07 x 0.34 x 1.12 | one-off | 97,322 | 1 | between the feet at ground level, looking along +X |
| ORRA-0937_Anemones_Young | primary | 0.12 x 0.09 x 0.05 | one-off | 22,736 | 1 | centre of the stone at ground level |
| ORRA-0938_Clams_Small | primary | 0.09 x 0.08 x 0.02 | one-off | 23,916 | 1 | centre of the group on the ground |
| ORRA-0939_NestInFork_Hatchlings | primary | 0.42 x 0.28 x 0.2 | one-off | 91,842 | 1 | centre of the bottom of the nest |
| ORRA-0940_Burrow_UnderStone | primary | 0.64 x 0.73 x 0.25 | one-off | 40,684 | 2 | centre of the mound at ground level; the hole faces -Y (Unreal: +Y) |
| ORRA-1421_Shorebird_Asleep | primary | 0.23 x 0.11 x 0.22 | one-off | 40,782 | 1 | between the feet at ground level, looking along +X |
| ORRA-1422_MarshBird_Stalking | primary | 0.99 x 0.23 x 1.08 | one-off | 31,152 | 1 | between the feet at ground level, looking along +X |
| ORRA-1423_Drake_Standing | primary | 0.57 x 0.22 x 0.44 | one-off | 36,988 | 1 | between the feet at ground level, looking along +X |
| ORRA-1424_Songbird_Singing | primary | 0.18 x 0.4 x 0.16 | one-off | 22,067 | 1 | top of the branch between the feet, looking along +X |
| ORRA-1425_Moth_EyeSpots | primary | 0.1 x 0.18 x 0.03 | one-off | 18,820 | 1 | under the body on the surface it sits on, looking along +X |
| ORRA-1426_TwilightButterfly_Basking | primary | 0.14 x 0.21 x 0.05 | one-off | 14,040 | 1 | under the feet, looking along +X |
| ORRA-1427_Dragonfly_OnStickTip | primary | 0.2 x 0.13 x 0.16 | one-off | 15,169 | 1 | centre of the body, 8 mm above the tip of the stick |
| ORRA-1428_CoastalCrab_ClawsUp | primary | 0.37 x 0.46 x 0.29 | one-off | 32,212 | 1 | under the body on the ground, looking along +X (it walks along Y) |
| ORRA-1429_RiverFish_Old | primary | 0.68 x 0.23 x 0.28 | one-off | 18,348 | 1 | centre of the body, looking along +X |
| ORRA-1430_Shoal_TurningFish | primary | 1.67 x 1.58 x 0.63 | one-off | 67,528 | 1 | middle of the shoal; the leading fish swim along +X |
| ORRA-1431_SnailShells_Large | primary | 0.23 x 0.2 x 0.07 | one-off | 30,548 | 1 | centre of the largest shell on the ground |
| ORRA-1432_Lizard_Basking | primary | 0.64 x 0.25 x 0.14 | one-off | 40,132 | 1 | between the feet at ground level, looking along +X |
| ORRA-1433_Hare_Standing | primary | 0.39 x 0.3 x 0.77 | one-off | 58,104 | 1 | between the feet at ground level, looking along +X |
| ORRA-1434_Fox_Resting | primary | 0.91 x 0.52 x 0.47 | one-off | 78,076 | 1 | between the feet at ground level, looking along +X |
| ORRA-1435_Goat_Billy | primary | 1.43 x 0.58 x 1.56 | one-off | 124,088 | 1 | between the feet at ground level, looking along +X |
| ORRA-1436_PackAnimal_Large | primary | 2.58 x 0.86 x 1.61 | one-off | 126,776 | 1 | between the feet at ground level, looking along +X |
| ORRA-1437_Anemone_Large | primary | 0.31 x 0.25 x 0.18 | one-off | 27,236 | 1 | centre of the boulder at ground level |
| ORRA-1438_Clam_LargeOld | primary | 0.2 x 0.19 x 0.1 | one-off | 15,976 | 1 | centre of the group on the ground |
| ORRA-1439_StickNest_Large | primary | 1.03 x 1.12 x 0.25 | one-off | 53,934 | 1 | centre of the bottom |
| ORRA-1440_Burrow_TwoEntrances | primary | 3.47 x 2.6 x 1.13 | one-off | 90,451 | 3 | centre of the bank at ground level; the holes face -Y (Unreal: +Y) |
| ORRA-0924_Fledgling_NoTwig | companion | 0.08 x 0.06 x 0.11 | one-off | 24,890 | 1 | point between the feet; put it on the top of a branch 1 cm thick |
| ORRA-1424_Songbird_Singing_NoBranch | companion | 0.12 x 0.06 x 0.16 | one-off | 21,876 | 1 | point between the feet; put it on the top of a branch 1.7 cm thick |
| ORRA-0926_Butterfly_Fresh_NoTwig | companion | 0.05 x 0.02 x 0.07 | one-off | 12,612 | 1 | point from which the chrysalis hangs |
| ORRA-1427_Dragonfly_Large_NoStick | companion | 0.12 x 0.13 x 0.03 | one-off | 15,112 | 1 | centre of the body, 8 mm above the surface it sits on |
| ORRA-0930_Fry_Single | companion | 0.04 x 0.01 x 0.01 | one-off | 972 | 1 | centre of the body, looking along +X |
| ORRA-1430_ShoalFish_Single | companion | 0.17 x 0.04 x 0.07 | one-off | 1,468 | 1 | centre of the body, looking along +X |
| ORRA-1438_Clam_LargeHalf | companion | 0.11 x 0.19 x 0.06 | one-off | 9,176 | 1 | centre on the ground |
| ORRA-0939_NestInFork_Empty | companion | 0.43 x 0.27 x 0.2 | one-off | 29,386 | 1 | centre of the bottom of the nest |
| ORRA-1439_StickNest_Large_Empty | companion | 1.15 x 1.13 x 0.25 | one-off | 52,861 | 1 | centre of the bottom |
| ORRA-1436_PackAnimal_Large_Saddle | companion | 2.11 x 0.8 x 1.14 | one-off | 16,448 | 3 | same pivot as ORRA-1436_PackAnimal_Large: put both at the same place |

### Notes per asset

* **ORRA-0921_ShorebirdChick**: Shorebird chick two days old, standing, 8.5 cm high: spotted down, stubs of wings, short bill.
* **ORRA-0922_MarshBird_Young**: Young marsh bird just out of the nest, 0.52 m high: neck drawn in, brown streaks, down on the crown.
* **ORRA-0923_Duckling**: Duckling sitting, 17 cm long, legs hidden under the body. Works on land and on water.
* **ORRA-0924_Fledgling**: Young songbird that has just left the nest, on a twig: round, speckled breast, stump of a tail, yellow corners of the bill.
* **ORRA-0925_Moth_RoofWinged**: Small moth with its wings folded over the back like a roof, 2.8 cm long, lichen colours. The flat side is z = 0: put it on bark, stone or wood.
* **ORRA-0926_Butterfly_FreshFromChrysalis**: Butterfly that has just crept out and hangs from its empty chrysalis below a twig; the wings are still small and soft.
* **ORRA-0927_Dragonfly_FreshOnReed**: Young dragonfly, still pale, wings shut over its back, on a green reed 0.26 m high. Below it hangs the empty skin of the larva.
* **ORRA-0928_CoastalCrab_Young**: Young crab pressed to the ground, 6 cm over the legs: claws folded before the mouth, pale mottled shell.
* **ORRA-0929_RiverFish_Young**: Young river fish in a swimming bend, 13 cm long: slender, large eyes, dark marks along the side.
* **ORRA-0930_FrySchool**: Tight cloud of 64 fry, each about 3.5 cm long, in 0.45 x 0.27 x 0.17 m. UV2 holds the swing of the tail (x) and a phase per fish (y) for a swimming movement in the material.
* **ORRA-0931_SnailShells_Tiny**: Seventeen shells between 4 and 12 mm, washed together round a flat pebble; two lie on top of it.
* **ORRA-0932_Lizard_Hatchling**: Hatchling with dark bands and its tail curled round, 0.13 m across.
* **ORRA-0933_Leveret**: Young hare pressed into the grass with its ears on its back, 0.24 m long.
* **ORRA-0934_FoxCub_Sitting**: Fox cub sitting with its tail round its feet, 0.36 m high.
* **ORRA-0935_GoatKid**: Kid a few weeks old, standing with one foreleg back, 0.42 m at the shoulder.
* **ORRA-0936_PackAnimal_Foal**: Foal of the pack animal, 0.85 m at the shoulder: leggy, woolly, without horns.
* **ORRA-0937_Anemones_Young**: Thirteen young anemones on a tide stone 12 cm long, some of them shut.
* **ORRA-0938_Clams_Small**: Five small clams between 2.5 and 4 cm that still hang together, shut or gaping, and two loose halves.
* **ORRA-0939_NestInFork_Hatchlings**: Cup nest 9 cm wide in the fork of a leafy branch, with four hatchlings that beg for food.
* **ORRA-0940_Burrow_UnderStone**: Little hole under a flat stone in a low hump of turf, 0.6 x 0.6 m, 0.16 m high without the grass. The hole lies above the ground, so the landscape needs no hole.
* **ORRA-1421_Shorebird_Asleep**: Large shorebird asleep on one leg, bill laid into the feathers of the back, 0.22 m high.
* **ORRA-1422_MarshBird_Stalking**: Large old marsh bird stalking, 1.08 m high: neck stretched forward, one foot lifted.
* **ORRA-1423_Drake_Standing**: Large drake standing ashore on webbed feet with its neck up, 0.44 m high, curled feathers on the tail.
* **ORRA-1424_Songbird_Singing**: Full-grown songbird singing on a stout branch: head up, bill open, tail spread.
* **ORRA-1425_Moth_EyeSpots**: Large moth, span 18 cm, with spread wings, an eye spot on every wing and broad comb feelers. The flat side is z = 0.
* **ORRA-1426_TwilightButterfly_Basking**: Large old butterfly basking with wings almost flat, span 21 cm; the scales are rubbed off in places.
* **ORRA-1427_Dragonfly_OnStickTip**: Large dragonfly with a broad grey-blue abdomen on the tip of a dead stick, wings drawn forward and down, span 13 cm.
* **ORRA-1428_CoastalCrab_ClawsUp**: Large old crab, shell 19 cm wide, that stands up and lifts its claws; weed and barnacles on the shell.
* **ORRA-1429_RiverFish_Old**: Large old river fish turning in the current, 0.67 m long: deep body, hooked jaw, torn fins.
* **ORRA-1430_Shoal_TurningFish**: Shoal of 46 fish of about 18 cm that swings round in a bow, 1.5 x 1.7 x 0.75 m. UV2 holds the swing of the tail (x) and a phase per fish (y).
* **ORRA-1431_SnailShells_Large**: Three old shells as large as a fist, a tall spire, a flat coil and one on its back with the mouth up, with barnacles, and two small ones between them.
* **ORRA-1432_Lizard_Basking**: Large old lizard with raised chest and a low crest, 0.65 m with the tail.
* **ORRA-1433_Hare_Standing**: Large hare standing on its hind legs, 0.76 m to the ear tips.
* **ORRA-1434_Fox_Resting**: Large old fox in its winter coat, lying on its elbows, 0.9 m from paw to tail.
* **ORRA-1435_Goat_Billy**: Old billy with long horns, neck mane and beard, head up, 0.92 m at the shoulder.
* **ORRA-1436_PackAnimal_Large**: Large old pack animal at rest, 1.5 m at the shoulder: head low, one hind leg eased, wide horns.
* **ORRA-1437_Anemone_Large**: Old anemone with four rows of thick feelers, 22 cm across, on a boulder; one shut and two young ones at its foot.
* **ORRA-1438_Clam_LargeOld**: Thick old clam with seven broad ribs, 24 cm wide: one half lies on its back, the other leans on it. Barnacles on the outside.
* **ORRA-1439_StickNest_Large**: Stick nest of a large marsh bird, 1.0 m wide and 0.2 m high, lined with reed and grass, with three large eggs. For a flat roof, a post, a stump or an islet.
* **ORRA-1440_Burrow_TwoEntrances**: Overgrown bank 3.2 m wide and 0.8 m high with a large and a smaller entrance, thrown-out earth, bare roots and a rotten stump. Both holes lie above the ground, so the landscape needs no hole.
* **ORRA-0924_Fledgling_NoTwig**: The same fledgling without the twig.
* **ORRA-1424_Songbird_Singing_NoBranch**: The same singing bird without the branch, for railings, ridges and your own branches.
* **ORRA-0926_Butterfly_Fresh_NoTwig**: Butterfly and chrysalis without the twig, for your own stems and window sills.
* **ORRA-1427_Dragonfly_Large_NoStick**: The same dragonfly without the stick.
* **ORRA-0930_Fry_Single**: One fry, straight, 3.5 cm. For your own schools with instancing or Niagara.
* **ORRA-1430_ShoalFish_Single**: One fish of the shoal, straight, 17 cm. For your own shoals with instancing or Niagara.
* **ORRA-1438_Clam_LargeHalf**: Single half of the large clam with the outside up.
* **ORRA-0939_NestInFork_Empty**: The same nest without young.
* **ORRA-1439_StickNest_Large_Empty**: The same stick nest without eggs.
* **ORRA-1436_PackAnimal_Large_Saddle**: Pack saddle for the large pack animal. Same make as ORRA-0436_PackAnimal_Saddle, measured again on this animal, because the saddle of the smaller one does not fit.

## Materials

| Slot | Tile (m) | Map size |
|---|---|---|
| M_BM_Anemone | 0.1 | 1024 px |
| M_BM_BarkFissured | 1.0 | 1024 px |
| M_BM_BarkPlated | 1.0 | 1024 px |
| M_BM_BrassAged | 0.5 | 512 px |
| M_BM_CastIron | 1.0 | 1024 px |
| M_BM_ClamShell | 0.1 | 1024 px |
| M_BM_ClothStriped | 1.0 | 1024 px |
| M_BM_DragonflyWing | 0.06 | 1024 px |
| M_BM_EarthPacked | 2.0 | 2048 px |
| M_BM_EggShell | 0.03 | 512 px |
| M_BM_Eyes | 0.02 | 512 px |
| M_BM_FoliageAtlas | 1.0 | 2048 px |
| M_BM_Horn | 0.1 | 512 px |
| M_BM_InsectHusk | 0.04 | 512 px |
| M_BM_KitchenTimber | 1.0 | 1024 px |
| M_BM_LeatherTan | 0.5 | 1024 px |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |
| M_BM_RopeFibre | 0.125 | 512 px |
| M_BM_RushCord | 0.25 | 512 px |
| M_BM_SailCanvas | 1.0 | 1024 px |
| M_BM_SkinButterflyFresh | 0.0709 | 1024 px |
| M_BM_SkinButterflyLarge | 0.1506 | 1024 px |
| M_BM_SkinCrabOld | 1.4855 | 2048 px |
| M_BM_SkinCrabYoung | 0.1595 | 1024 px |
| M_BM_SkinDragonflyLarge | 0.1105 | 1024 px |
| M_BM_SkinDragonflyYoung | 0.0569 | 1024 px |
| M_BM_SkinDrakeStanding | 1.1194 | 2048 px |
| M_BM_SkinDuckling | 0.2368 | 1024 px |
| M_BM_SkinFledgling | 0.1877 | 1024 px |
| M_BM_SkinFoxCub | 1.1245 | 1024 px |
| M_BM_SkinFoxOld | 1.9939 | 2048 px |
| M_BM_SkinFry | 0.0327 | 512 px |
| M_BM_SkinGoatBilly | 3.2963 | 2048 px |
| M_BM_SkinGoatKid | 1.5675 | 1024 px |
| M_BM_SkinHareBig | 1.1989 | 1024 px |
| M_BM_SkinHatchling | 0.074 | 512 px |
| M_BM_SkinLeveret | 0.4806 | 1024 px |
| M_BM_SkinLizardOld | 0.9447 | 1024 px |
| M_BM_SkinLizardYoung | 0.2473 | 1024 px |
| M_BM_SkinMarshBirdOld | 1.525 | 2048 px |
| M_BM_SkinMarshBirdYoung | 0.7002 | 1024 px |
| M_BM_SkinMothLarge | 0.147 | 1024 px |
| M_BM_SkinMothSmall | 0.0404 | 1024 px |
| M_BM_SkinPackFoal | 3.0648 | 2048 px |
| M_BM_SkinPackOx | 5.0633 | 2048 px |
| M_BM_SkinRiverFishOld | 0.639 | 2048 px |
| M_BM_SkinRiverFishYoung | 0.1186 | 1024 px |
| M_BM_SkinShoalFish | 0.1445 | 1024 px |
| M_BM_SkinShoreChick | 0.1429 | 1024 px |
| M_BM_SkinShorebirdRoost | 0.4324 | 1024 px |
| M_BM_SkinSongbirdSinging | 0.2291 | 1024 px |
| M_BM_SnailShell | 0.04 | 1024 px |
| M_BM_WillowRod | 0.25 | 512 px |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 18 passed clean, 32 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0921_ShorebirdChick: texel_density: M_BM_SkinShoreChick: 0.288x the density its 0.1429 m tile implies
* ORRA-0921_ShorebirdChick: normals: 0 zero-length/non-finite, 8.91% of corners oppose their face
* ORRA-0922_MarshBird_Young: normals: 0 zero-length/non-finite, 10.46% of corners oppose their face
* ORRA-0923_Duckling: texel_density: M_BM_SkinDuckling: 0.293x the density its 0.2368 m tile implies
* ORRA-0923_Duckling: normals: 0 zero-length/non-finite, 8.92% of corners oppose their face
* ORRA-0924_Fledgling: normals: 0 zero-length/non-finite, 6.16% of corners oppose their face
* ORRA-0925_Moth_RoofWinged: texel_density: M_BM_Eyes: 4.59x the density its 0.02 m tile implies
* ORRA-0925_Moth_RoofWinged: normals: 0 zero-length/non-finite, 3.05% of corners oppose their face
* ORRA-0926_Butterfly_FreshFromChrysalis: texel_density: M_BM_Eyes: 3.3x the density its 0.02 m tile implies
* ORRA-0926_Butterfly_FreshFromChrysalis: normals: 0 zero-length/non-finite, 2.01% of corners oppose their face
* ORRA-0927_Dragonfly_FreshOnReed: texel_density: M_BM_DragonflyWing: 2.41x the density its 0.06 m tile implies; M_BM_Eyes: 2.01x the density its 0.02 m tile implies
* ORRA-0928_CoastalCrab_Young: texel_density: M_BM_Eyes: 3.16x the density its 0.02 m tile implies
* ORRA-0931_SnailShells_Tiny: texel_density: M_BM_SnailShell: 3.79x the density its 0.04 m tile implies
* ORRA-0933_Leveret: texel_density: M_BM_SkinLeveret: 0.29x the density its 0.4806 m tile implies
* ORRA-0933_Leveret: normals: 0 zero-length/non-finite, 10.06% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-0934_FoxCub_Sitting: texel_density: M_BM_SkinFoxCub: 0.289x the density its 1.1245 m tile implies
* ORRA-0934_FoxCub_Sitting: normals: 0 zero-length/non-finite, 10.18% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-0935_GoatKid: texel_density: M_BM_Eyes: 0.395x the density its 0.02 m tile implies
* ORRA-0935_GoatKid: normals: 0 zero-length/non-finite, 10.63% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-0936_PackAnimal_Foal: texel_density: M_BM_SkinPackFoal: 0.287x the density its 3.0648 m tile implies; M_BM_Eyes: 0.274x the density its 0.02 m tile implies
* ORRA-0936_PackAnimal_Foal: normals: 0 zero-length/non-finite, 19.88% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-0937_Anemones_Young: texel_density: M_BM_Anemone: 6.38x the density its 0.1 m tile implies
* ORRA-0938_Clams_Small: texel_density: M_BM_ClamShell: 2.68x the density its 0.1 m tile implies
* ORRA-1421_Shorebird_Asleep: normals: 0 zero-length/non-finite, 1.10% of corners oppose their face
* ORRA-1422_MarshBird_Stalking: normals: 0 zero-length/non-finite, 3.09% of corners oppose their face
* ORRA-1425_Moth_EyeSpots: normals: 0 zero-length/non-finite, 6.18% of corners oppose their face
* ORRA-1426_TwilightButterfly_Basking: normals: 0 zero-length/non-finite, 3.03% of corners oppose their face
* ORRA-1429_RiverFish_Old: texel_density: M_BM_Eyes: 0.396x the density its 0.02 m tile implies
* ORRA-1431_SnailShells_Large: texel_density: M_BM_SnailShell: 0.325x the density its 0.04 m tile implies
* ORRA-1432_Lizard_Basking: degenerate_triangles: 1 of 40132 triangles have (near) zero area
* ORRA-1433_Hare_Standing: texel_density: M_BM_SkinHareBig: 0.299x the density its 1.1989 m tile implies; M_BM_Eyes: 0.423x the density its 0.02 m tile implies
* ORRA-1433_Hare_Standing: normals: 0 zero-length/non-finite, 11.02% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-1434_Fox_Resting: texel_density: M_BM_SkinFoxOld: 0.276x the density its 1.9939 m tile implies
* ORRA-1434_Fox_Resting: normals: 0 zero-length/non-finite, 12.30% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-1435_Goat_Billy: texel_density: M_BM_SkinGoatBilly: 0.271x the density its 3.2963 m tile implies; M_BM_Eyes: 0.278x the density its 0.02 m tile implies
* ORRA-1435_Goat_Billy: normals: 0 zero-length/non-finite, 21.20% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-1436_PackAnimal_Large: texel_density: M_BM_SkinPackOx: 0.275x the density its 5.0633 m tile implies; M_BM_Eyes: 0.189x the density its 0.02 m tile implies
* ORRA-1436_PackAnimal_Large: normals: 0 zero-length/non-finite, 19.26% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat)
* ORRA-1438_Clam_LargeOld: texel_density: M_BM_ClamShell: 0.348x the density its 0.1 m tile implies
* ORRA-1439_StickNest_Large: texel_density: M_BM_EggShell: 0.272x the density its 0.03 m tile implies
* ORRA-0924_Fledgling_NoTwig: normals: 0 zero-length/non-finite, 6.18% of corners oppose their face
* ORRA-0926_Butterfly_Fresh_NoTwig: texel_density: M_BM_Eyes: 3.3x the density its 0.02 m tile implies
* ORRA-0926_Butterfly_Fresh_NoTwig: normals: 0 zero-length/non-finite, 2.02% of corners oppose their face
* ORRA-1438_Clam_LargeHalf: texel_density: M_BM_ClamShell: 0.346x the density its 0.1 m tile implies
* ORRA-1436_PackAnimal_Large_Saddle: pivot: origin is 0.731 m outside the bounds
* ORRA-1436_PackAnimal_Large_Saddle: texel_density: M_BM_RopeFibre: 2.1x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Dragonfly wings** (`M_BM_DragonflyWing`) are partly transparent: Masked with dithering or Translucent, two-sided. Nanite does not take translucent slots.
* **Leaves, grass and reed** are masked cards, two-sided foliage, the same atlas as in the flora batches.
* **Fur and feather cards** use the skin material of the animal itself: opaque, two-sided.

## What goes together
| Place | Pieces |
|---|---|
| Marsh and river | `0921` to `0923`, `0927`, `0929`, `0930`, `1421` to `1423`, `1427`, `1429`, `1430`, nest `1439` |
| Hedge and orchard | `0924` to `0926`, `0939`, `1424` to `1426` |
| Tide line | `0928`, `0931`, `0937`, `0938` and their large sisters |
| Farms | goats `0935`, `1435`, pack animals `0936`, `1436` with its saddle |
| Hill paths | `0932` to `0934`, `0940`, `1432` to `1434`, `1440` |

* **Drake and duckling:** the drake stands and is for the shore only. The duckling has no visible legs and swims when sunk by 1.8 cm.
* **Songbirds** come with and without their twig. The branch under the feet is 1 cm thick for the fledgling and 1.7 cm for the singing bird.
* **Saddle `ORRA-1436_PackAnimal_Large_Saddle`** is cut to the large animal. The saddle of `0436` does not fit it.
* **Burrows** have their holes above the ground. The landscape needs no hole.

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. Small animals are shown large: read the size in the asset table, not in the picture. Ground, water and walls in the `_assembly_*.png` pictures are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 50 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind. For this batch the check was made finer, so that it also sees animals of a few centimetres.
* **Fur:** the FBX check warns about "normals against the winding" on the eight animals with hair locks. This is on purpose: the undersides of the locks are lit like the coat around them, so the fur looks soft and not like small dark spikes. The manifest names these meshes (`custom_normals`). Import the normals; do not recalculate them.

## Known weak points
* Nothing here has been seen in Unreal.
* **No animal is rigged or animated.** An animal that stands perfectly still is noticed after a few seconds. The sleeping, lying and basking ones hide it best; the stalking bird and the singing bird need a rig or a short moment.
* **The poses are not neutral.** They cannot share the skeleton pose of Batch_017 without posing work.
* **Hatchlings, eggs and nest are one mesh.** The empty nests are separate pieces.
* **Collision is simple:** one box per animal, two or three for the burrows. Nobody can crawl into a hole.
* **Fins, wings and hair are stiff.**
