# Batch_068 - Local wildlife: in shelter, by the water, and other rest poses

Catalog rows **ORRA-1921 to 1940** (variant V4, sheltered from the wind), **ORRA-2421 to 2440** (V5, river or coastal habitat form) and **ORRA-2921 to 2940** (V6, asymmetric or alternate rest pose):
60 assets, 78 meshes. They complete the wildlife of Batch_017 (`ORRA-0421` to `0440`) and Batch_040 (young and full-grown animals). **With this batch every one of the 3,000 catalog rows has its files.**

**None is an older animal with a new name.** Every pose was built from its own joints: the fox lies in a ring, walks with its nose on the sand or stretches; the marsh bird sinks its neck, strikes or preens. The V5 animals are other builds, not only other poses: a hare of the salt marsh, a stout stream bird, a long-billed shorebird, a water lizard with a rudder tail, a crab with paddles.
Only the coat patterns are taken over, so that a family still looks like a family.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for the animals
* **They are still models.** One pose, closed mesh, no bones, no weights, no animation. `rig_joints.json` holds suggested joint positions (metres, left side) as a help for a rigger. It is not a rig, and these poses are not neutral: for a rig, start from Batch_017.
* **They look along +X** (Unreal: +X). The pivot is between the feet at ground level unless the table says otherwise. Three animals stand in water: their pivot is at the **water line** (`2423`, `2433`, `2436`), like the floating nest `2439` and the river bank `2440`.
* **They are our own animals.** They stay close to real anatomy, but none is a copy of a certain species, scan or bought model.
* **Fur, down and feathers are thin spikes of real geometry over a painted coat.** Closer than about 2 m the coats look smooth between the spikes.

## Three forms at a glance
| Row | In shelter (V4) | By the water (V5) | Other rest pose (V6) |
|---|---|---|---|
| 21 Shorebird | pressed down behind a stone | long bill, probing wet sand | stretching a wing and a leg |
| 22 Marsh bird | hunched, neck drawn in | striking at a fish | preening |
| 23 River duck | asleep in a ball | head down, tail up | scratching its cheek |
| 24 Songbird | fluffed up beside a stub | stream bird on a wet stone | sorting a drooped wing |
| 25 Moth | in a crack of bark | rolled round a reed | torn wing, sitting askew |
| 26 Butterfly | hanging under a leaf | drinking from wet mud | worn, on a dry seed head |
| 27 Dragonfly | under a bent reed leaf | dark wings, on a stream-side stem | tail bent up, on a stone |
| 28 Crab | under a ledge, half in the sand | swimming form with paddles | six legs, one claw growing back |
| 29 River fish | resting on the bottom | silver, back from the sea | old and scarred, rolling on its side |
| 30 School | 44 in the lee of a stone | 60 slim ones in a ribbon | open ring with stragglers |
| 31 Snail shells | 19 sealed in a cleft | winkles and limpets on a tide stone | broken open |
| 32 Lizard | curled up in a hollow | water lizard on driftwood | looking back, tail grown again |
| 33 Hare | in its form in long grass | salt-marsh hare, drinking | washing an ear |
| 34 Fox | asleep in a ring | nose to the tide line | stretching |
| 35 Goat | lying down | forefeet on a sea-worn ledge | grazing on its knees, one horn |
| 36 Pack animal | tail to the wind | wading in to drink | asleep, head laid back |
| 37 Anemones | in a shaded nook | shut at low tide | leaning in the current |
| 38 Clams | half buried in sand | river mussels, mother of pearl | unequal pair with a bored hole |
| 39 Nest | moss dome under a ledge | floating nest in the reed | slipped out of its fork, broken egg |
| 40 Burrow | under a root, leaves before it | in a river bank, with a slide | roof fallen in |

## LOD advice
| Use | Setting |
|---|---|
| Standing still as scenery | Nanite on, thin parts keep area (`Preserve Area`) |
| Rigged later (skeletal mesh) | LOD1 50 %, LOD2 22 %, LOD3 8 % at screen sizes 0.35, 0.15, 0.05 |
| Birds, hares and foxes beyond 60 m | hide them |
| Schools `1930`, `2430`, `2930` | one mesh each; move them in the material (UV2: x = swing of the tail, y = phase) |
| Insects, crabs, shells, clams, anemones | cull at 15 m |

The percentages are a starting point, not a measurement.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1921_Shorebird_BehindStone | primary | 0.61 x 0.47 x 0.13 | one-off | 72,260 | 3 | between the feet at ground level, looking along +X |
| ORRA-1921_Shorebird_Crouched_Alone | companion | 0.25 x 0.12 x 0.11 | one-off | 53,092 | 1 | between the feet at ground level, looking along +X |
| ORRA-2421_Shorebird_LongBillProbing | primary | 0.55 x 0.33 x 0.2 | one-off | 59,922 | 3 | between the feet at ground level, looking along +X |
| ORRA-2421_Shorebird_Probing_Alone | companion | 0.28 x 0.09 x 0.2 | one-off | 44,116 | 3 | between the feet at ground level, looking along +X |
| ORRA-2921_Shorebird_WingLegStretch | primary | 0.28 x 0.15 x 0.23 | one-off | 57,676 | 5 | between the feet at ground level, looking along +X |
| ORRA-1922_MarshBird_Hunched | primary | 0.41 x 0.2 x 0.75 | one-off | 41,886 | 4 | between the feet at ground level, looking along +X |
| ORRA-2422_MarshBird_FishingLunge | primary | 0.73 x 0.22 x 0.43 | one-off | 27,666 | 4 | between the feet at ground level, looking along +X |
| ORRA-2922_MarshBird_Preening | primary | 0.45 x 0.22 x 0.82 | one-off | 28,986 | 3 | between the feet at ground level, looking along +X |
| ORRA-1923_RiverDuck_AsleepInABall | primary | 0.43 x 0.21 x 0.25 | one-off | 42,328 | 3 | between the feet at ground level, looking along +X |
| ORRA-2423_RiverDuck_Dabbling | primary | 0.35 x 0.26 x 0.59 | one-off | 35,272 | 5 | on the water line, under the middle of the body; the mesh reaches below z = 0 |
| ORRA-2923_RiverDuck_ScratchingCheek | primary | 0.5 x 0.23 x 0.32 | one-off | 31,762 | 4 | between the feet at ground level, looking along +X |
| ORRA-1924_Songbird_FluffedByStub | primary | 0.17 x 0.25 x 0.25 | one-off | 48,982 | 3 | the point on the branch between its feet; the wood reaches below z = 0 |
| ORRA-1924_Songbird_Fluffed_Alone | companion | 0.13 x 0.06 x 0.09 | one-off | 47,876 | 1 | between its feet, on whatever it sits on |
| ORRA-2424_Streambird_WetStone | primary | 0.25 x 0.16 x 0.17 | one-off | 31,264 | 5 | between the feet, on the top of the stone; the stone reaches below z = 0 |
| ORRA-2424_Streambird_Alone | companion | 0.14 x 0.06 x 0.09 | one-off | 22,692 | 3 | between the feet at ground level, looking along +X |
| ORRA-2924_Songbird_SortingWing | primary | 0.14 x 0.28 x 0.12 | one-off | 25,682 | 2 | the point on the branch between its feet; the wood reaches below z = 0 |
| ORRA-2924_Songbird_Sorting_Alone | companion | 0.11 x 0.06 x 0.12 | one-off | 25,344 | 1 | between its feet, on whatever it sits on |
| ORRA-1925_Moth_InACrackOfBark | primary | 0.2 x 0.05 x 0.28 | one-off | 102,968 | 1 | on the bark under the middle of the moth; the bark faces -Y (Unreal: +Y) |
| ORRA-1925_Moth_WingsFolded_NoBark | companion | 0.04 x 0.02 x 0.07 | one-off | 15,932 | 1 | under the body on the wall it sits on; its back faces -Y (Unreal: +Y), head up |
| ORRA-2425_Moth_RolledRoundAReed | primary | 0.2 x 0.03 x 0.36 | one-off | 13,372 | 1 | in the reed stem beside the middle of the moth |
| ORRA-2425_Moth_Rolled_NoReed | companion | 0.02 x 0.01 x 0.06 | one-off | 12,488 | 1 | on the surface of the stem beside the middle of the moth; fits stems of 8 to 9 mm |
| ORRA-2925_Moth_TornWing | primary | 0.06 x 0.07 x 0.04 | one-off | 15,464 | 1 | under the body on the surface it sits on, looking along +X |
| ORRA-1926_Butterfly_UnderALeaf | primary | 0.27 x 0.09 x 0.15 | one-off | 13,068 | 1 | where the feet hold the leaf |
| ORRA-1926_Butterfly_WingsShut_NoLeaf | companion | 0.09 x 0.03 x 0.09 | one-off | 12,092 | 1 | where the feet hold on; it hangs down from there |
| ORRA-2426_Butterfly_DrinkingAtMud | primary | 0.18 x 0.14 x 0.09 | one-off | 24,248 | 1 | middle of the mud patch at ground level, looking along +X |
| ORRA-2426_Butterfly_Drinking_NoMud | companion | 0.07 x 0.06 x 0.07 | one-off | 11,976 | 1 | under the feet, looking along +X |
| ORRA-2926_Butterfly_WornOnSeedHead | primary | 0.11 x 0.13 x 0.35 | one-off | 37,212 | 1 | top of the seed head under the feet; the stalk reaches 25 cm below it |
| ORRA-1927_Dragonfly_UnderABentLeaf | primary | 0.34 x 0.06 x 0.45 | one-off | 10,972 | 1 | in the thorax, 1.5 cm below the bend of the leaf; the back faces -Y (Unreal: +Y), head up |
| ORRA-1927_Dragonfly_Hanging_NoLeaf | companion | 0.1 x 0.02 x 0.08 | one-off | 10,264 | 1 | in the thorax; the feet hold on 1.5 cm above and 5 mm behind it |
| ORRA-2427_DarkWinged_AtTheStream | primary | 0.15 x 0.12 x 0.36 | one-off | 11,358 | 1 | in the thorax, looking along +X |
| ORRA-2927_Dragonfly_TailRaised_OnStone | primary | 0.17 x 0.13 x 0.07 | one-off | 17,214 | 1 | under the middle of the stone at ground level, looking along +X |
| ORRA-2927_Dragonfly_TailRaised_NoStone | companion | 0.08 x 0.09 x 0.03 | one-off | 11,100 | 1 | under the feet, looking along +X |
| ORRA-1939_DomedNest_UnderALedge | primary | 0.5 x 0.38 x 0.44 | one-off | 56,496 | 5 | under the middle of the stone at ground level; the open side faces -Y (Unreal: +Y) |
| ORRA-1939_DomedNest_Hatchlings_Alone | companion | 0.18 x 0.17 x 0.16 | one-off | 73,784 | 1 | under the middle of the nest; the entrance faces -Y (Unreal: +Y) |
| ORRA-2439_FloatingNest_InTheReed | primary | 0.94 x 1.06 x 1.54 | one-off | 40,431 | 1 | middle of the raft at the water line; the stems reach 0.42 m below it |
| ORRA-2439_FloatingNest_Empty | companion | 1.04 x 1.06 x 1.55 | one-off | 37,571 | 1 | middle of the raft at the water line; the stems reach 0.42 m below it |
| ORRA-2939_SlippedNest_BrokenEgg | primary | 0.4 x 0.25 x 0.33 | one-off | 37,579 | 1 | in the fork of the branch |
| ORRA-1940_Burrow_UnderARoot | primary | 1.6 x 1.44 x 0.6 | one-off | 46,250 | 4 | middle of the hump at ground level; the hole faces -Y (Unreal: +Y) |
| ORRA-2440_Burrow_RiverBankSlide | primary | 2.09 x 1.46 x 1.15 | one-off | 74,160 | 4 | middle of the bank at the water line; the hole faces -Y (Unreal: +Y) |
| ORRA-2940_Burrow_RoofFallenIn | primary | 1.65 x 1.67 x 0.58 | one-off | 95,366 | 4 | middle of the hump at ground level; the trench opens towards -Y (Unreal: +Y) |
| ORRA-1933_Hare_InItsForm | primary | 0.86 x 0.65 x 0.3 | one-off | 61,543 | 1 | middle of the hollow at ground level, looking along +X |
| ORRA-1933_Hare_InItsForm_Alone | companion | 0.5 x 0.29 x 0.21 | one-off | 43,092 | 1 | between the feet at ground level, looking along +X |
| ORRA-2433_Hare_SaltMarshDrinking | primary | 0.5 x 0.29 x 0.29 | one-off | 50,668 | 1 | between the feet at the water line, looking along +X |
| ORRA-2933_Hare_WashingAnEar | primary | 0.41 x 0.29 x 0.54 | one-off | 52,380 | 1 | between the feet at ground level, looking along +X |
| ORRA-1934_Fox_CurledAsleep | primary | 0.41 x 0.48 x 0.23 | one-off | 62,996 | 1 | middle of the ring at ground level |
| ORRA-2434_Fox_NoseToTheSand | primary | 0.84 x 0.24 x 0.42 | one-off | 56,256 | 1 | between the feet at ground level, looking along +X |
| ORRA-2934_Fox_Stretching | primary | 0.95 x 0.25 x 0.52 | one-off | 65,540 | 1 | between the feet at ground level, looking along +X |
| ORRA-1935_Goat_LyingDown | primary | 1.15 x 0.51 x 0.92 | one-off | 94,110 | 2 | under the middle of the body at ground level, looking along +X |
| ORRA-2435_Goat_ForefeetOnLedge | primary | 1.35 x 0.75 x 1.54 | one-off | 109,560 | 5 | under the body at the height of the hind feet, looking along +X |
| ORRA-2435_Goat_ForefeetUp_Alone | companion | 1.16 x 0.4 x 1.51 | one-off | 101,598 | 3 | under the body at the height of the hind feet, looking along +X |
| ORRA-2935_Goat_GrazingOnKnees | primary | 1.17 x 0.39 x 0.83 | one-off | 100,158 | 3 | between the feet at ground level, looking along +X |
| ORRA-1936_PackAnimal_TailToTheWind | primary | 1.95 x 0.72 x 1.35 | one-off | 116,098 | 4 | between the feet at ground level, looking along +X |
| ORRA-2436_PackAnimal_WadingToDrink | primary | 2.01 x 0.66 x 1.36 | one-off | 109,426 | 4 | under the body at the WATER LINE; the feet stand 0.30 m deeper |
| ORRA-2936_PackAnimal_AsleepHeadBack | primary | 2.11 x 1.13 x 0.89 | one-off | 103,990 | 3 | under the middle of the body at ground level, looking along +X |
| ORRA-1928_Crab_UnderALedge | primary | 0.54 x 0.47 x 0.17 | one-off | 39,824 | 3 | under the crab on the sand, looking along +X |
| ORRA-1928_Crab_Buried_Alone | companion | 0.21 x 0.17 x 0.05 | one-off | 23,684 | 1 | under the crab on the sand, looking along +X; the shell reaches below z = 0 |
| ORRA-2428_Crab_Swimming | primary | 0.34 x 0.29 x 0.09 | one-off | 33,756 | 1 | between the feet at ground level, looking along +X |
| ORRA-2928_Crab_ClawGrowingBack | primary | 0.32 x 0.3 x 0.1 | one-off | 29,332 | 1 | between the feet at ground level, looking along +X |
| ORRA-1929_Fish_RestingOnTheBottom | primary | 0.35 x 0.2 x 0.1 | one-off | 18,444 | 1 | on the river bed under the body, looking along +X |
| ORRA-2429_Fish_SeaRunSilver | primary | 0.59 x 0.12 x 0.18 | one-off | 15,108 | 1 | middle of the body |
| ORRA-2929_Fish_ScarredRubbing | primary | 0.44 x 0.18 x 0.15 | one-off | 16,220 | 1 | on the river bed under the body, looking along +X |
| ORRA-1930_SmallFish_InTheLeeOfAStone | primary | 0.73 x 0.27 x 0.2 | one-off | 55,088 | 1 | middle of the school; put it under water |
| ORRA-2430_SilverRibbon_AlongTheShore | primary | 2.33 x 0.49 x 0.18 | one-off | 102,960 | 1 | middle of the school; put it under water |
| ORRA-2930_LooseRing_WithStragglers | primary | 1.85 x 1.55 x 0.58 | one-off | 48,444 | 1 | middle of the ring; put it under water |
| ORRA-1932_Lizard_CurledInAHollow | primary | 0.42 x 0.36 x 0.21 | one-off | 59,752 | 4 | middle of the hollow at ground level |
| ORRA-1932_Lizard_Curled_Alone | companion | 0.25 x 0.21 x 0.06 | one-off | 44,252 | 1 | middle of the ring on the ground |
| ORRA-2432_WaterLizard_OnDriftwood | primary | 0.8 x 0.23 x 0.17 | one-off | 41,260 | 2 | under the trunk at ground level |
| ORRA-2432_WaterLizard_Alone | companion | 0.49 x 0.18 x 0.13 | one-off | 36,268 | 1 | between the feet on the branch or stone it sits on |
| ORRA-2932_Lizard_RegrownTail | primary | 0.33 x 0.18 x 0.07 | one-off | 31,664 | 1 | between the feet at ground level, looking along +X |
| ORRA-1931_SnailShells_SealedInACleft | primary | 0.3 x 0.19 x 0.22 | one-off | 94,296 | 1 | under the middle of the stone |
| ORRA-2431_WinklesAndLimpets_TideStone | primary | 0.24 x 0.18 x 0.11 | one-off | 57,670 | 1 | under the middle of the stone |
| ORRA-2931_SnailShells_BrokenOpen | primary | 0.18 x 0.1 x 0.03 | one-off | 56,944 | 1 | between the feet at ground level, looking along +X |
| ORRA-1937_Anemones_ShadedNook | primary | 0.38 x 0.28 x 0.26 | one-off | 64,200 | 4 | under the middle of the rock |
| ORRA-2437_Anemones_ShutAtLowTide | primary | 0.3 x 0.21 x 0.19 | one-off | 27,758 | 1 | under the middle of the stone |
| ORRA-2937_Anemones_InTheCurrent | primary | 0.3 x 0.22 x 0.15 | one-off | 38,928 | 2 | under the middle of the stone; the current runs along +X |
| ORRA-1938_Clams_HalfBuriedInSand | primary | 0.27 x 0.23 x 0.05 | one-off | 26,842 | 3 | between the feet at ground level, looking along +X |
| ORRA-2438_RiverMussels_MotherOfPearl | primary | 0.16 x 0.17 x 0.04 | one-off | 21,560 | 1 | between the feet at ground level, looking along +X |
| ORRA-2938_Clams_UnequalPairBored | primary | 0.17 x 0.1 x 0.06 | one-off | 18,524 | 1 | between the feet at ground level, looking along +X |

### Notes per asset

* **ORRA-1921_Shorebird_BehindStone**: Small shorebird pressed flat on gravelly sand behind a water-worn stone, feathers fluffed, head drawn in between the shoulders. Whole piece 61 x 47 cm, stone 12 cm high, the bird 25 cm long and 10 cm high. The edge of the ground dives under z = 0.
* **ORRA-1921_Shorebird_Crouched_Alone**: The same crouched shorebird without stone and ground: 25 cm long, 10 cm high.
* **ORRA-2421_Shorebird_LongBillProbing**: Long-billed shorebird of the mud flats, larger than ORRA-0421 and without its dark breast band: it leans far forward, the tip of the 9 cm bill in wet sand. Bird 28 cm long, 19 cm high. The patch of wet sand, 55 x 33 cm, has old bill holes and two shallow puddles (slot M_BM_WaterFilm).
* **ORRA-2421_Shorebird_Probing_Alone**: The same probing shorebird without the sand: the bill reaches 7 mm below z = 0.
* **ORRA-2921_Shorebird_WingLegStretch**: Shorebird stretching the wing and the leg of its right side backwards while it stands on the left leg. 28 cm long, 23 cm high; left and right side are different.
* **ORRA-1922_MarshBird_Hunched**: Marsh bird in bad weather: neck folded into the shoulders, feathers fluffed, both feet down. 75 cm high; ORRA-0422 stands 87 cm high.
* **ORRA-2422_MarshBird_FishingLunge**: Marsh bird in the moment of fishing: deep crouch, neck shot forward and down, the bill tip at the water line z = 0. Legs dark and wet at the bottom. 73 cm long, 43 cm high.
* **ORRA-2922_MarshBird_Preening**: Marsh bird preening: neck bent back over the right shoulder, the bill lifts single feathers out of the wing. 82 cm high.
* **ORRA-1923_RiverDuck_AsleepInABall**: Drake asleep on the ground, body drawn into a ball, bill under raised shoulder feathers, eyes shut, feet hidden. 43 cm long, 25 cm high.
* **ORRA-2423_RiverDuck_Dabbling**: Drake dabbling: tail up, head and breast under water, one webbed foot pushes. z = 0 is the water line: 28 cm stand above it, 31 cm hang below it. No water mesh; everything under the line is painted darker.
* **ORRA-2923_RiverDuck_ScratchingCheek**: Drake on its left leg, leaning over it, scratching its cheek with the right foot. 50 cm long, 32 cm high; left and right side are different.
* **ORRA-1924_Songbird_FluffedByStub**: Songbird fluffed into a ball, pressed against the lee side of an upright broken stub on its branch. Bird 13 cm long with its tail, wood 25 cm high and 25 cm wide.
* **ORRA-1924_Songbird_Fluffed_Alone**: The same fluffed songbird without wood, 13 cm long, 9 cm high; its toes are closed round a twig 12 mm thick.
* **ORRA-2424_Streambird_WetStone**: Stout stream bird with a white bib and a short cocked tail on a rounded stone, wet below. Bird 14 cm long and 9 cm high, stone 25 x 16 cm.
* **ORRA-2424_Streambird_Alone**: The same stream bird without the stone, for stones of your own: 14 cm long, 9 cm high, feet flat on z = 0.
* **ORRA-2924_Songbird_SortingWing**: Songbird with its head turned right back, drawing the feathers of the drooped right wing through its bill, on a twig with leaves. Bird 11 cm long, twig 28 cm.
* **ORRA-2924_Songbird_Sorting_Alone**: The same preening songbird without the twig; its toes are closed round a twig 11 mm thick.
* **ORRA-1925_Moth_InACrackOfBark**: Bark-grey moth pressed into a crack, fore wings laid over each other; it sits on a piece of bark 19 cm wide.
* **ORRA-1925_Moth_WingsFolded_NoBark**: The same moth without the bark, for your own trunks and walls.
* **ORRA-2425_Moth_RolledRoundAReed**: Straw-coloured moth with its wings rolled round a reed stem; the stem is 36 cm long.
* **ORRA-2425_Moth_Rolled_NoReed**: The same moth without the reed. Its wings close round a stem of 8 to 9 mm.
* **ORRA-2925_Moth_TornWing**: Moth sitting askew: its left fore wing is torn off at half length and stands up. The flat side is z = 0.
* **ORRA-1926_Butterfly_UnderALeaf**: Butterfly hanging under a big leaf with shut wings.
* **ORRA-1926_Butterfly_WingsShut_NoLeaf**: The same butterfly without the leaf, for ledges, eaves and your own plants.
* **ORRA-2426_Butterfly_DrinkingAtMud**: Small dark butterfly with its tongue in wet mud, wings half shut; the patch of mud is 18 cm long.
* **ORRA-2426_Butterfly_Drinking_NoMud**: The same butterfly without the mud.
* **ORRA-2926_Butterfly_WornOnSeedHead**: Old butterfly with rubbed scales; its right hind wing has broken off. It sits tilted on a dry seed head.
* **ORRA-1927_Dragonfly_UnderABentLeaf**: Ochre dragonfly hanging upright under the bend of a reed leaf, span 10 cm.
* **ORRA-1927_Dragonfly_Hanging_NoLeaf**: The same dragonfly without the leaf.
* **ORRA-2427_DarkWinged_AtTheStream**: Slender green-blue dragonfly with broad dark wings shut above its back, on a rush stem.
* **ORRA-2927_Dragonfly_TailRaised_OnStone**: Rust-red dragonfly on a stone, wings pulled forward and down, abdomen bent up and to its left.
* **ORRA-2927_Dragonfly_TailRaised_NoStone**: The same dragonfly without the stone.
* **ORRA-1939_DomedNest_UnderALedge**: Ball of moss and grass, 15 cm wide, under a limestone ledge; the entrance is in its side.
* **ORRA-1939_DomedNest_Hatchlings_Alone**: The same nest without the ledge; two hatchlings look out of the entrance.
* **ORRA-2439_FloatingNest_InTheReed**: Floating nest of water plants, 0.55 m wide, tied to nine reed stems, with five eggs.
* **ORRA-2439_FloatingNest_Empty**: The same nest without eggs.
* **ORRA-2939_SlippedNest_BrokenEgg**: Last year's cup nest has slid out of its fork and hangs by its own grass; half an egg shell is caught in it.
* **ORRA-1940_Burrow_UnderARoot**: Hole under a thick root in a low bank, 1.4 m wide, with dry leaves blown in front of it.
* **ORRA-2440_Burrow_RiverBankSlide**: Entrance in a steep river bank just above the water, with a wet slide worn into the clay.
* **ORRA-2940_Burrow_RoofFallenIn**: Old burrow whose roof has come down: an open trench with clods, the thrown-out earth to one side, a second hole begun and given up.
* **ORRA-1933_Hare_InItsForm**: Hare pressed flat into its form, a hollow in long grass; the grass behind it leans over its back, ears flat.
* **ORRA-1933_Hare_InItsForm_Alone**: The same hare without its hollow, to lay in grass of your own.
* **ORRA-2433_Hare_SaltMarshDrinking**: Grey hare of the salt marsh crouching to drink; mouth at the water line z = 0, forelegs and chin wet.
* **ORRA-2933_Hare_WashingAnEar**: Hare sitting up, the left ear drawn down between both forepaws; left and right side are different.
* **ORRA-1934_Fox_CurledAsleep**: Fox asleep in a ring with its brush over nose and feet, eyes shut, 0.47 m across.
* **ORRA-2434_Fox_NoseToTheSand**: Fox walking along the tide line with its nose down; legs, belly and brush wet.
* **ORRA-2934_Fox_Stretching**: Fox stretching after sleep: elbows down, rump and brush up.
* **ORRA-1935_Goat_LyingDown**: Goat lying down with folded legs, head up, eyes half shut.
* **ORRA-2435_Goat_ForefeetOnLedge**: Goat with its forefeet on a tide-worn ledge, 0.30 and 0.37 m up, looking out to one side.
* **ORRA-2435_Goat_ForefeetUp_Alone**: The same goat without the ledge: put the forefeet on something 0.30 m (left) and 0.37 m (right) high, 0.28 and 0.39 m in front of the pivot.
* **ORRA-2935_Goat_GrazingOnKnees**: Goat grazing on its knees, the right horn broken off.
* **ORRA-1936_PackAnimal_TailToTheWind**: Pack animal standing with its tail to the wind: head low, feet close together, long hair blown forward.
* **ORRA-2436_PackAnimal_WadingToDrink**: Pack animal drinking; mouth at the water line z = 0, the feet 0.30 m below it, legs wet.
* **ORRA-2936_PackAnimal_AsleepHeadBack**: Pack animal asleep on the ground: head laid back along the left flank, right foreleg stretched out.
* **ORRA-1928_Crab_UnderALedge**: Crab pressed into the sand under a ledge, sand on its shell, claws folded.
* **ORRA-1928_Crab_Buried_Alone**: The same crab without ledge and sand: the lower part of the shell lies under z = 0.
* **ORRA-2428_Crab_Swimming**: Swimming crab: flat grey-green shell with a spine on each side, last pair of legs broadened to paddles.
* **ORRA-2928_Crab_ClawGrowingBack**: Crab with six walking legs instead of eight, a large left claw and a small pale right one that is growing back.
* **ORRA-1929_Fish_RestingOnTheBottom**: Bottom fish at rest: broad head, eyes on top, breast fins spread on the ground, two back fins.
* **ORRA-2429_Fish_SeaRunSilver**: Sea-run fish fresh from salt water: slim, silver, dark back, deeply forked tail.
* **ORRA-2929_Fish_ScarredRubbing**: Old scarred fish that rolls on its side and rubs on the gravel: right breast fin and tail are damaged.
* **ORRA-1930_SmallFish_InTheLeeOfAStone**: 44 small fish packed into the still water behind a stone, all heads up the current.
* **ORRA-2430_SilverRibbon_AlongTheShore**: 60 slim silver fish, 11 to 17 cm long, in a winding ribbon.
* **ORRA-2930_LooseRing_WithStragglers**: 33 fish circling in an open ring, three of them just coming in.
* **ORRA-1932_Lizard_CurledInAHollow**: Lizard curled up in a weathered hollow of the rock, tail round its feet.
* **ORRA-1932_Lizard_Curled_Alone**: The same lizard without the rock.
* **ORRA-2432_WaterLizard_OnDriftwood**: Dark water lizard with a tall rudder tail on a stranded trunk.
* **ORRA-2432_WaterLizard_Alone**: The same lizard without the trunk; the tail hangs below the pivot.
* **ORRA-2932_Lizard_RegrownTail**: Lizard looking back over its shoulder with the left forefoot lifted; the end of its tail has grown back short and plain.
* **ORRA-1931_SnailShells_SealedInACleft**: 19 garden snail shells side by side in a cleft of a mossy limestone block, mouths pressed to the rock.
* **ORRA-2431_WinklesAndLimpets_TideStone**: 14 winkles, 7 limpets and a crust of barnacles on a wet tide stone.
* **ORRA-2931_SnailShells_BrokenOpen**: Three broken shells with real wall thickness (one shows its twisted spindle), six shards and two whole shells.
* **ORRA-1937_Anemones_ShadedNook**: Eleven anemones under an overhang, nine open and two shut.
* **ORRA-2437_Anemones_ShutAtLowTide**: Eight shut anemones and one half open one hang on the side of a wet stone; three carry a water drop.
* **ORRA-2937_Anemones_InTheCurrent**: Seven anemones that lean over in a current along +X; the one in front is parting in two.
* **ORRA-1938_Clams_HalfBuriedInSand**: One clam stands half buried, an empty pair lies beside it; four breathing holes in the sand.
* **ORRA-2438_RiverMussels_MotherOfPearl**: River mussels: an open pair, a single half and a shut young one; dark skin outside, mother of pearl inside.
* **ORRA-2938_Clams_UnequalPairBored**: Unequal pair: deep lower half, flat upper half with a bored hole 4 mm wide; a broken half beside it.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_Anemone | 0.1 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_ClamShell | 0.1 | 1024 px |  |
| M_BM_DragonflyWing | 0.06 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_EggShell | 0.03 | 512 px |  |
| M_BM_Eyes | 0.02 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_Horn | 0.1 | 512 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_MusselShell | 0.1 | 1024 px |  |
| M_BM_RushCord | 0.25 | 512 px |  |
| M_BM_SkinBottomFish | 0.3855 | 1024 px |  |
| M_BM_SkinButterflyDrinking | 0.0844 | 1024 px |  |
| M_BM_SkinButterflyUnderLeaf | 0.108 | 1024 px |  |
| M_BM_SkinButterflyWorn | 0.1214 | 1024 px |  |
| M_BM_SkinCrabHidden | 0.5156 | 1024 px |  |
| M_BM_SkinCrabRegrown | 0.8217 | 1024 px |  |
| M_BM_SkinCrabSwimming | 0.9301 | 1024 px |  |
| M_BM_SkinDragonflyNightWing | 0.0796 | 1024 px |  |
| M_BM_SkinDragonflyRust | 0.0893 | 1024 px |  |
| M_BM_SkinDragonflyUnderLeaf | 0.0824 | 1024 px |  |
| M_BM_SkinDuckAsleep | 0.7641 | 2048 px |  |
| M_BM_SkinDuckDabbling | 0.9257 | 2048 px |  |
| M_BM_SkinDuckScratching | 0.9041 | 2048 px |  |
| M_BM_SkinFoxBow | 1.9179 | 1024 px |  |
| M_BM_SkinFoxCurl | 1.0446 | 2048 px |  |
| M_BM_SkinFoxShore | 1.5684 | 1024 px |  |
| M_BM_SkinGoatClimb | 3.2982 | 2048 px |  |
| M_BM_SkinGoatKneel | 2.5436 | 2048 px |  |
| M_BM_SkinGoatLying | 2.4556 | 2048 px |  |
| M_BM_SkinHareForm | 0.7886 | 1024 px |  |
| M_BM_SkinHareSalt | 0.9651 | 1024 px |  |
| M_BM_SkinHareWash | 1.2292 | 1024 px |  |
| M_BM_SkinHatchling | 0.074 | 512 px |  |
| M_BM_SkinLizardCurled | 0.5289 | 1024 px |  |
| M_BM_SkinLizardRegrown | 0.6472 | 1024 px |  |
| M_BM_SkinLizardWater | 0.8388 | 1024 px |  |
| M_BM_SkinMarshBirdHunched | 0.8884 | 2048 px |  |
| M_BM_SkinMarshBirdLunge | 1.045 | 2048 px |  |
| M_BM_SkinMarshBirdPreen | 1.0463 | 2048 px |  |
| M_BM_SkinMothInBark | 0.0937 | 1024 px |  |
| M_BM_SkinMothOnReed | 0.0564 | 1024 px |  |
| M_BM_SkinMothTornWing | 0.0824 | 1024 px |  |
| M_BM_SkinPackLying | 3.9498 | 2048 px |  |
| M_BM_SkinPackWade | 4.2691 | 2048 px |  |
| M_BM_SkinPackWind | 4.2148 | 2048 px |  |
| M_BM_SkinSandEel | 0.1482 | 512 px |  |
| M_BM_SkinScarredFish | 0.3801 | 2048 px |  |
| M_BM_SkinSeaRunFish | 0.5216 | 2048 px |  |
| M_BM_SkinShoalFish | 0.1445 | 1024 px |  |
| M_BM_SkinShorebirdCrouch | 0.4008 | 1024 px |  |
| M_BM_SkinShorebirdProbe | 0.4089 | 1024 px |  |
| M_BM_SkinShorebirdStretch | 0.476 | 1024 px |  |
| M_BM_SkinSmallFish | 0.0702 | 512 px |  |
| M_BM_SkinSongbirdFluffed | 0.2025 | 1024 px |  |
| M_BM_SkinSongbirdPreen | 0.2231 | 1024 px |  |
| M_BM_SkinStreambird | 0.2271 | 1024 px |  |
| M_BM_SnailShell | 0.04 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 42 passed clean, 36 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1921_Shorebird_BehindStone: texel_density: M_BM_SkinShorebirdCrouch: 0.297x the density its 0.4008 m tile implies
* ORRA-1921_Shorebird_Crouched_Alone: texel_density: M_BM_SkinShorebirdCrouch: 0.297x the density its 0.4008 m tile implies
* ORRA-1922_MarshBird_Hunched: texel_density: M_BM_SkinMarshBirdHunched: 0.286x the density its 0.8884 m tile implies
* ORRA-1924_Songbird_FluffedByStub: texel_density: M_BM_SkinSongbirdFluffed: 0.288x the density its 0.2025 m tile implies
* ORRA-1924_Songbird_Fluffed_Alone: texel_density: M_BM_SkinSongbirdFluffed: 0.288x the density its 0.2025 m tile implies
* ORRA-1925_Moth_InACrackOfBark: texel_density: M_BM_Eyes: 2.36x the density its 0.02 m tile implies; M_BM_BarkFissured: 2.92x the density its 1.0 m tile implies
* ORRA-1925_Moth_InACrackOfBark: normals: 0 zero-length/non-finite, 2.25% of corners oppose their face
* ORRA-1925_Moth_WingsFolded_NoBark: texel_density: M_BM_Eyes: 2.36x the density its 0.02 m tile implies
* ORRA-2425_Moth_RolledRoundAReed: texel_density: M_BM_Eyes: 3.6x the density its 0.02 m tile implies
* ORRA-2425_Moth_Rolled_NoReed: texel_density: M_BM_Eyes: 3.6x the density its 0.02 m tile implies
* ORRA-2925_Moth_TornWing: texel_density: M_BM_Eyes: 2.68x the density its 0.02 m tile implies
* ORRA-1926_Butterfly_UnderALeaf: texel_density: M_BM_Eyes: 2.32x the density its 0.02 m tile implies
* ORRA-1926_Butterfly_WingsShut_NoLeaf: texel_density: M_BM_Eyes: 2.32x the density its 0.02 m tile implies
* ORRA-2426_Butterfly_DrinkingAtMud: texel_density: M_BM_Eyes: 2.97x the density its 0.02 m tile implies
* ORRA-2426_Butterfly_Drinking_NoMud: texel_density: M_BM_Eyes: 2.97x the density its 0.02 m tile implies
* ORRA-2926_Butterfly_WornOnSeedHead: texel_density: M_BM_Eyes: 2.07x the density its 0.02 m tile implies
* ORRA-2927_Dragonfly_TailRaised_OnStone: degenerate_triangles: 2 of 17214 triangles have (near) zero area
* ORRA-2927_Dragonfly_TailRaised_NoStone: degenerate_triangles: 2 of 11100 triangles have (near) zero area
* ORRA-2439_FloatingNest_InTheReed: texel_density: M_BM_EggShell: 0.363x the density its 0.03 m tile implies
* ORRA-1933_Hare_InItsForm: texel_density: M_BM_SkinHareForm: 0.291x the density its 0.7886 m tile implies; M_BM_Eyes: 0.474x the density its 0.02 m tile implies
* ORRA-1933_Hare_InItsForm_Alone: texel_density: M_BM_SkinHareForm: 0.291x the density its 0.7886 m tile implies; M_BM_Eyes: 0.474x the density its 0.02 m tile implies
* ORRA-2433_Hare_SaltMarshDrinking: texel_density: M_BM_Eyes: 0.474x the density its 0.02 m tile implies
* ORRA-2933_Hare_WashingAnEar: texel_density: M_BM_Eyes: 0.474x the density its 0.02 m tile implies
* ORRA-1934_Fox_CurledAsleep: texel_density: M_BM_SkinFoxCurl: 0.282x the density its 1.0446 m tile implies
* ORRA-2434_Fox_NoseToTheSand: texel_density: M_BM_SkinFoxShore: 0.291x the density its 1.5684 m tile implies
* ORRA-2934_Fox_Stretching: texel_density: M_BM_SkinFoxBow: 0.291x the density its 1.9179 m tile implies
* ORRA-1935_Goat_LyingDown: texel_density: M_BM_SkinGoatLying: 0.277x the density its 2.4556 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies
* ORRA-2435_Goat_ForefeetOnLedge: texel_density: M_BM_SkinGoatClimb: 0.273x the density its 3.2982 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies
* ORRA-2435_Goat_ForefeetUp_Alone: texel_density: M_BM_SkinGoatClimb: 0.273x the density its 3.2982 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies
* ORRA-2935_Goat_GrazingOnKnees: texel_density: M_BM_SkinGoatKneel: 0.273x the density its 2.5436 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies
* ORRA-1936_PackAnimal_TailToTheWind: texel_density: M_BM_SkinPackWind: 0.277x the density its 4.2148 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies
* ORRA-2436_PackAnimal_WadingToDrink: texel_density: M_BM_SkinPackWade: 0.28x the density its 4.2691 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies
* ORRA-2936_PackAnimal_AsleepHeadBack: texel_density: M_BM_SkinPackLying: 0.278x the density its 3.9498 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies
* ORRA-2431_WinklesAndLimpets_TideStone: texel_density: M_BM_ClamShell: 2.04x the density its 0.1 m tile implies
* ORRA-1937_Anemones_ShadedNook: texel_density: M_BM_Anemone: 2.53x the density its 0.1 m tile implies
* ORRA-2437_Anemones_ShutAtLowTide: texel_density: M_BM_ClamShell: 2.53x the density its 0.1 m tile implies
* ORRA-2937_Anemones_InTheCurrent: texel_density: M_BM_Anemone: 2.14x the density its 0.1 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Dragonfly wings** (`M_BM_DragonflyWing`) of `1927` and `2927` are partly transparent: Masked with dithering or Translucent, two-sided. Nanite does not take translucent slots. The dark wings of `2427` are opaque and need nothing special.
* **Leaves, grass and reed** are two-sided foliage without an opacity mask (real shapes, the atlas has no alpha channel), the same atlas as in the flora batches.
* **Fur and feather spikes** use the skin material of the animal itself: opaque, one-sided, no masked cards.
* **Water is not part of any piece.** Place your own surface at the height that the table names. Wet fur, mud and stone are in the vertex colour (R).

## What goes together
| Place | Pieces |
|---|---|
| Marsh and pool | `1921` to `1923`, `2421` to `2423`, `2922`, `2923`, `2436`, floating nest `2439`, `2425`, `1927` |
| Stream | `2424`, `2427`, `2432`, `2438`, `2440` |
| Tide line | `1928`, `2928`, `2431`, `2437`, `1938`, `2938`, `2433`, `2434` |
| Under water | `2428`, `1929`, `2429`, `2929`, the schools, `1937`, `2937` |
| Hedge, garden and wall | `1924`, `2924`, `1925`, `2925`, `1926`, `2926`, `2927`, `1931`, `2931`, `1932`, `2932`, `1939`, `2939` |
| Pasture | `1935`, `2435`, `2935`, `1936`, `2936` |
| Edge of the wood | `1933`, `2933`, `1934`, `2934`, `1940`, `2940` |

* **The wind:** the V4 pieces turn their back to it or hide from it. Turn `1936` so that its tail points against the wind of the map, and the open side of `1921`, `1928`, `1939` and `1940` away from it.
* **With and without base:** companions called `_Alone`, `_NoLeaf`, `_NoReed`, `_NoBark`, `_NoMud` or `_NoStone` are the same animal without its stone, leaf or ground, for your own scenery.
* **`2435`** needs steps of 0.30 and 0.37 m when you use it without its ledge.
* **`2934`** (the stretching fox) and `1934` (asleep) are one animal: use one or the other, not both side by side.
* **Burrows** have their holes above the ground. The landscape needs no hole.

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. Small animals are shown large: read the size in the asset table, not in the picture. Ground, water and walls in the `_assembly_*.png` pictures are stand-ins and not part of the delivery; plants and boulders in them come from other batches.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 78 files, no failure; 37 files carry a notice (texture finer or coarser than the nominal tile on a small part (35), normals (1), degenerate triangles (2)). Results per piece are in `validation/`.
* **Direction of the faces:** 78 of 78 meshes face outwards (`validation/orientation_report.json`).
* **Fur:** every lock has normals of its own, turned towards the viewer. Import the normals; do not recalculate them, or the coats look like small hard spikes.

## Known weak points
* Nothing here has been seen in Unreal.
* **No animal is rigged or animated.** An animal that stands perfectly still is noticed after a few seconds. The sleeping, lying and hiding ones hide it best; the striking bird, the stretching fox, the scratching duck and the swimming animals need a rig or a very short moment.
* **The poses are not neutral.** They cannot share the skeleton pose of Batch_017 without posing work.
* **The heaviest pieces:** `1936_PackAnimal_TailToTheWind` 116,098, `2435_Goat_ForefeetOnLedge` 109,560, `2436_PackAnimal_WadingToDrink` 109,426, `2936_PackAnimal_AsleepHeadBack` 103,990, `1925_Moth_InACrackOfBark` 102,968, `2430_SilverRibbon_AlongTheShore` 102,960, `2435_Goat_ForefeetUp_Alone` 101,598, `2935_Goat_GrazingOnKnees` 100,158. They are meant for Nanite; without it they need LODs first.
* **Collision is simple:** boxes for the animals, a few hulls for stones and banks. Insects, shells and fish do not need any; switch it off for them. Nobody can crawl into a hole.
* **Fins, wings, leaves and hair are stiff.**

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1928`, `2428` and `2928` (crabs): the eyes now stand on stalks that grow out of the shell and sit in a cup. `1927`, `2427` and `2927` (dragonflies): the eyes are closed at the back and sit on the head; before, they were open half shells that stood off it. Origin, size, connection points, collision and material names are unchanged.
