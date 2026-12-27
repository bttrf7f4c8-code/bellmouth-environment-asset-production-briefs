# Validation: Batch_068

78 assets re-imported in Blender 5.2.6 LTS: **41 pass, 37 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_ClamShell_BC.png`, `T_BM_ClamShell_N.png`, `T_BM_ClamShell_ORM.png`: invalid values in a few pixels at the hinge had left black pixels in BC and N and turned the occlusion channel of the whole picture black, so that shells came out far too dark; repaired, and the hinge edge now meets the rim edge.
- `T_BM_Anemone_BC.png`: feeler tips that run over the edge of the picture ended in a hard dark spot; the upper and lower edge now meet.
- `T_BM_DragonflyWing_BC.png`, `T_BM_DragonflyWing_N.png`, `T_BM_DragonflyWing_ORM.png`: wing tips and hinges that run over the edge of the picture; the upper and lower edge of both wings now meet.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1921_Shorebird_BehindStone | WARN | 72260 | 3 | 0.61 x 0.47 x 0.13 | WARN `texel_density`: M_BM_SkinShorebirdCrouch: 0.297x the density its 0.4008 m tile implies |
| ORRA-1921_Shorebird_Crouched_Alone | WARN | 53092 | 1 | 0.25 x 0.12 x 0.11 | WARN `texel_density`: M_BM_SkinShorebirdCrouch: 0.297x the density its 0.4008 m tile implies |
| ORRA-2421_Shorebird_LongBillProbing | PASS | 59922 | 3 | 0.55 x 0.33 x 0.20 |  |
| ORRA-2421_Shorebird_Probing_Alone | PASS | 44116 | 3 | 0.28 x 0.09 x 0.20 |  |
| ORRA-2921_Shorebird_WingLegStretch | PASS | 57676 | 5 | 0.28 x 0.15 x 0.23 |  |
| ORRA-1922_MarshBird_Hunched | WARN | 41886 | 4 | 0.41 x 0.20 x 0.75 | WARN `texel_density`: M_BM_SkinMarshBirdHunched: 0.286x the density its 0.8884 m tile implies |
| ORRA-2422_MarshBird_FishingLunge | PASS | 27666 | 4 | 0.73 x 0.22 x 0.43 |  |
| ORRA-2922_MarshBird_Preening | PASS | 28986 | 3 | 0.45 x 0.22 x 0.82 |  |
| ORRA-1923_RiverDuck_AsleepInABall | PASS | 42328 | 3 | 0.43 x 0.21 x 0.25 |  |
| ORRA-2423_RiverDuck_Dabbling | PASS | 35272 | 5 | 0.35 x 0.26 x 0.59 |  |
| ORRA-2923_RiverDuck_ScratchingCheek | PASS | 31762 | 4 | 0.50 x 0.23 x 0.32 |  |
| ORRA-1924_Songbird_FluffedByStub | WARN | 48982 | 3 | 0.17 x 0.25 x 0.25 | WARN `texel_density`: M_BM_SkinSongbirdFluffed: 0.288x the density its 0.2025 m tile implies |
| ORRA-1924_Songbird_Fluffed_Alone | WARN | 47876 | 1 | 0.13 x 0.06 x 0.09 | WARN `texel_density`: M_BM_SkinSongbirdFluffed: 0.288x the density its 0.2025 m tile implies |
| ORRA-2424_Streambird_WetStone | PASS | 31264 | 5 | 0.25 x 0.16 x 0.17 |  |
| ORRA-2424_Streambird_Alone | PASS | 22692 | 3 | 0.14 x 0.06 x 0.09 |  |
| ORRA-2924_Songbird_SortingWing | PASS | 25682 | 2 | 0.14 x 0.28 x 0.12 |  |
| ORRA-2924_Songbird_Sorting_Alone | PASS | 25344 | 1 | 0.11 x 0.06 x 0.12 |  |
| ORRA-1925_Moth_InACrackOfBark | WARN | 102968 | 1 | 0.20 x 0.05 x 0.28 | WARN `texel_density`: M_BM_Eyes: 2.36x the density its 0.02 m tile implies; M_BM_BarkFissured: 2.92x the density its 1.0 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 2.25% of corners oppose their face |
| ORRA-1925_Moth_WingsFolded_NoBark | WARN | 15932 | 1 | 0.04 x 0.02 x 0.07 | WARN `texel_density`: M_BM_Eyes: 2.36x the density its 0.02 m tile implies |
| ORRA-2425_Moth_RolledRoundAReed | WARN | 13372 | 1 | 0.20 x 0.03 x 0.36 | WARN `texel_density`: M_BM_Eyes: 3.6x the density its 0.02 m tile implies |
| ORRA-2425_Moth_Rolled_NoReed | WARN | 12488 | 1 | 0.02 x 0.01 x 0.06 | WARN `texel_density`: M_BM_Eyes: 3.6x the density its 0.02 m tile implies |
| ORRA-2925_Moth_TornWing | WARN | 15464 | 1 | 0.06 x 0.07 x 0.04 | WARN `texel_density`: M_BM_Eyes: 2.68x the density its 0.02 m tile implies |
| ORRA-1926_Butterfly_UnderALeaf | WARN | 13068 | 1 | 0.27 x 0.09 x 0.15 | WARN `texel_density`: M_BM_Eyes: 2.32x the density its 0.02 m tile implies |
| ORRA-1926_Butterfly_WingsShut_NoLeaf | WARN | 12092 | 1 | 0.09 x 0.03 x 0.09 | WARN `texel_density`: M_BM_Eyes: 2.32x the density its 0.02 m tile implies |
| ORRA-2426_Butterfly_DrinkingAtMud | WARN | 24248 | 1 | 0.18 x 0.14 x 0.09 | WARN `texel_density`: M_BM_Eyes: 2.97x the density its 0.02 m tile implies |
| ORRA-2426_Butterfly_Drinking_NoMud | WARN | 11976 | 1 | 0.07 x 0.06 x 0.07 | WARN `texel_density`: M_BM_Eyes: 2.97x the density its 0.02 m tile implies |
| ORRA-2926_Butterfly_WornOnSeedHead | WARN | 37212 | 1 | 0.11 x 0.13 x 0.35 | WARN `texel_density`: M_BM_Eyes: 2.07x the density its 0.02 m tile implies |
| ORRA-1927_Dragonfly_UnderABentLeaf | PASS | 10804 | 1 | 0.34 x 0.06 x 0.45 |  |
| ORRA-1927_Dragonfly_Hanging_NoLeaf | PASS | 10096 | 1 | 0.10 x 0.02 x 0.08 |  |
| ORRA-2427_DarkWinged_AtTheStream | WARN | 11190 | 1 | 0.15 x 0.12 x 0.36 | WARN `texel_density`: M_BM_Eyes: 2.15x the density its 0.02 m tile implies |
| ORRA-2927_Dragonfly_TailRaised_OnStone | WARN | 17046 | 1 | 0.17 x 0.13 x 0.07 | WARN `degenerate_triangles`: 2 of 17046 triangles have (near) zero area |
| ORRA-2927_Dragonfly_TailRaised_NoStone | WARN | 10932 | 1 | 0.08 x 0.09 x 0.03 | WARN `degenerate_triangles`: 2 of 10932 triangles have (near) zero area |
| ORRA-1939_DomedNest_UnderALedge | PASS | 56496 | 5 | 0.50 x 0.38 x 0.44 |  |
| ORRA-1939_DomedNest_Hatchlings_Alone | PASS | 73784 | 1 | 0.18 x 0.17 x 0.16 |  |
| ORRA-2439_FloatingNest_InTheReed | WARN | 40431 | 1 | 0.94 x 1.06 x 1.54 | WARN `texel_density`: M_BM_EggShell: 0.363x the density its 0.03 m tile implies |
| ORRA-2439_FloatingNest_Empty | PASS | 37571 | 1 | 1.04 x 1.06 x 1.55 |  |
| ORRA-2939_SlippedNest_BrokenEgg | PASS | 37579 | 1 | 0.40 x 0.25 x 0.33 |  |
| ORRA-1940_Burrow_UnderARoot | PASS | 46250 | 4 | 1.60 x 1.44 x 0.60 |  |
| ORRA-2440_Burrow_RiverBankSlide | PASS | 74160 | 4 | 2.09 x 1.46 x 1.15 |  |
| ORRA-2940_Burrow_RoofFallenIn | PASS | 95366 | 4 | 1.65 x 1.67 x 0.58 |  |
| ORRA-1933_Hare_InItsForm | WARN | 61543 | 1 | 0.86 x 0.65 x 0.30 | WARN `texel_density`: M_BM_SkinHareForm: 0.291x the density its 0.7886 m tile implies; M_BM_Eyes: 0.474x the density its 0.02 m tile implies |
| ORRA-1933_Hare_InItsForm_Alone | WARN | 43092 | 1 | 0.50 x 0.29 x 0.21 | WARN `texel_density`: M_BM_SkinHareForm: 0.291x the density its 0.7886 m tile implies; M_BM_Eyes: 0.474x the density its 0.02 m tile implies |
| ORRA-2433_Hare_SaltMarshDrinking | WARN | 50668 | 1 | 0.50 x 0.29 x 0.29 | WARN `texel_density`: M_BM_Eyes: 0.474x the density its 0.02 m tile implies |
| ORRA-2933_Hare_WashingAnEar | WARN | 52380 | 1 | 0.41 x 0.29 x 0.54 | WARN `texel_density`: M_BM_Eyes: 0.474x the density its 0.02 m tile implies |
| ORRA-1934_Fox_CurledAsleep | WARN | 62996 | 1 | 0.41 x 0.48 x 0.23 | WARN `texel_density`: M_BM_SkinFoxCurl: 0.282x the density its 1.0446 m tile implies |
| ORRA-2434_Fox_NoseToTheSand | WARN | 56256 | 1 | 0.84 x 0.24 x 0.42 | WARN `texel_density`: M_BM_SkinFoxShore: 0.291x the density its 1.5684 m tile implies |
| ORRA-2934_Fox_Stretching | WARN | 65540 | 1 | 0.95 x 0.25 x 0.52 | WARN `texel_density`: M_BM_SkinFoxBow: 0.291x the density its 1.9179 m tile implies |
| ORRA-1935_Goat_LyingDown | WARN | 94110 | 2 | 1.15 x 0.51 x 0.92 | WARN `texel_density`: M_BM_SkinGoatLying: 0.277x the density its 2.4556 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies |
| ORRA-2435_Goat_ForefeetOnLedge | WARN | 109560 | 5 | 1.35 x 0.75 x 1.54 | WARN `texel_density`: M_BM_SkinGoatClimb: 0.273x the density its 3.2982 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies |
| ORRA-2435_Goat_ForefeetUp_Alone | WARN | 101598 | 3 | 1.16 x 0.40 x 1.51 | WARN `texel_density`: M_BM_SkinGoatClimb: 0.273x the density its 3.2982 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies |
| ORRA-2935_Goat_GrazingOnKnees | WARN | 100158 | 3 | 1.17 x 0.39 x 0.83 | WARN `texel_density`: M_BM_SkinGoatKneel: 0.273x the density its 2.5436 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies |
| ORRA-1936_PackAnimal_TailToTheWind | WARN | 116098 | 4 | 1.95 x 0.72 x 1.35 | WARN `texel_density`: M_BM_SkinPackWind: 0.277x the density its 4.2148 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies |
| ORRA-2436_PackAnimal_WadingToDrink | WARN | 109426 | 4 | 2.01 x 0.66 x 1.36 | WARN `texel_density`: M_BM_SkinPackWade: 0.28x the density its 4.2691 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies |
| ORRA-2936_PackAnimal_AsleepHeadBack | WARN | 103990 | 3 | 2.11 x 1.13 x 0.89 | WARN `texel_density`: M_BM_SkinPackLying: 0.278x the density its 3.9498 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies |
| ORRA-1928_Crab_UnderALedge | PASS | 39472 | 3 | 0.54 x 0.47 x 0.17 |  |
| ORRA-1928_Crab_Buried_Alone | PASS | 23332 | 1 | 0.21 x 0.17 x 0.05 |  |
| ORRA-2428_Crab_Swimming | PASS | 33404 | 1 | 0.34 x 0.29 x 0.09 |  |
| ORRA-2928_Crab_ClawGrowingBack | PASS | 28980 | 1 | 0.32 x 0.30 x 0.10 |  |
| ORRA-1929_Fish_RestingOnTheBottom | PASS | 18444 | 1 | 0.35 x 0.20 x 0.10 |  |
| ORRA-2429_Fish_SeaRunSilver | PASS | 15108 | 1 | 0.59 x 0.12 x 0.18 |  |
| ORRA-2929_Fish_ScarredRubbing | PASS | 16220 | 1 | 0.44 x 0.18 x 0.15 |  |
| ORRA-1930_SmallFish_InTheLeeOfAStone | PASS | 55088 | 1 | 0.73 x 0.27 x 0.20 |  |
| ORRA-2430_SilverRibbon_AlongTheShore | PASS | 102960 | 1 | 2.33 x 0.49 x 0.18 |  |
| ORRA-2930_LooseRing_WithStragglers | PASS | 48444 | 1 | 1.85 x 1.55 x 0.58 |  |
| ORRA-1932_Lizard_CurledInAHollow | PASS | 59752 | 4 | 0.42 x 0.36 x 0.21 |  |
| ORRA-1932_Lizard_Curled_Alone | PASS | 44252 | 1 | 0.25 x 0.21 x 0.06 |  |
| ORRA-2432_WaterLizard_OnDriftwood | PASS | 41260 | 2 | 0.80 x 0.23 x 0.17 |  |
| ORRA-2432_WaterLizard_Alone | PASS | 36268 | 1 | 0.49 x 0.18 x 0.13 |  |
| ORRA-2932_Lizard_RegrownTail | PASS | 31664 | 1 | 0.33 x 0.18 x 0.07 |  |
| ORRA-1931_SnailShells_SealedInACleft | PASS | 94296 | 1 | 0.30 x 0.19 x 0.22 |  |
| ORRA-2431_WinklesAndLimpets_TideStone | WARN | 57670 | 1 | 0.24 x 0.18 x 0.11 | WARN `texel_density`: M_BM_ClamShell: 2.04x the density its 0.1 m tile implies |
| ORRA-2931_SnailShells_BrokenOpen | PASS | 56944 | 1 | 0.18 x 0.10 x 0.03 |  |
| ORRA-1937_Anemones_ShadedNook | WARN | 64200 | 4 | 0.38 x 0.28 x 0.26 | WARN `texel_density`: M_BM_Anemone: 2.53x the density its 0.1 m tile implies |
| ORRA-2437_Anemones_ShutAtLowTide | WARN | 27758 | 1 | 0.30 x 0.21 x 0.19 | WARN `texel_density`: M_BM_ClamShell: 2.53x the density its 0.1 m tile implies |
| ORRA-2937_Anemones_InTheCurrent | WARN | 38928 | 2 | 0.30 x 0.22 x 0.15 | WARN `texel_density`: M_BM_Anemone: 2.14x the density its 0.1 m tile implies |
| ORRA-1938_Clams_HalfBuriedInSand | PASS | 26842 | 3 | 0.27 x 0.23 x 0.05 |  |
| ORRA-2438_RiverMussels_MotherOfPearl | PASS | 21560 | 1 | 0.16 x 0.17 x 0.04 |  |
| ORRA-2938_Clams_UnequalPairBored | PASS | 18524 | 1 | 0.17 x 0.10 x 0.06 |  |

## Batch-level

- PASS `textures:M_BM_Anemone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClamShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DragonflyWing`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EggShell`: BC, N, ORM at 512 px
- PASS `textures:M_BM_Eyes`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Horn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MusselShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinBottomFish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinButterflyDrinking`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinButterflyUnderLeaf`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinButterflyWorn`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinCrabHidden`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinCrabRegrown`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinCrabSwimming`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDragonflyNightWing`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDragonflyRust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDragonflyUnderLeaf`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDuckAsleep`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinDuckDabbling`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinDuckScratching`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinFoxBow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinFoxCurl`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinFoxShore`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinGoatClimb`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinGoatKneel`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinGoatLying`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinHareForm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinHareSalt`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinHareWash`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinHatchling`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinLizardCurled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinLizardRegrown`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinLizardWater`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMarshBirdHunched`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMarshBirdLunge`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMarshBirdPreen`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMothInBark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMothOnReed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMothTornWing`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinPackLying`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinPackWade`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinPackWind`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinSandEel`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinScarredFish`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinSeaRunFish`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinShoalFish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShorebirdCrouch`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShorebirdProbe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShorebirdStretch`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinSmallFish`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinSongbirdFluffed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinSongbirdPreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinStreambird`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SnailShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
