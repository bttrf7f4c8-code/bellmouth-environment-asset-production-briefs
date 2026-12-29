# Batch_017 - Local wildlife and lore ruins

Forty families: twenty animals and traces of animals (rows 0421 to 0440) and twenty ruins (0441 to 0460).

## Rules for the animals

* **They are still models.** One neutral pose, closed mesh, no bones, no weights, no animation. `rig_joints.json` holds suggested joint positions for the fourteen that would move (left side, metres); it is a help for a rigger, not a rig.
* **They look along +X** (Unreal: +X). The pivot is between the feet, or as noted in the manifest: the fish swim round their own centre, the songbird sits on z = 0.
* **They are our own animals.** Built up from simple bodies in `orra_creatures.py`, `orra_animals.py`, `orra_birds.py` and `orra_small.py`. They stay close to real anatomy, but none is a copy of a certain species, scan or bought model.
* **Fur and feathers are thin spikes of real geometry over a painted coat.** Grass and leaves are flat shapes cut out as geometry; only the wings of the dragonflies use an opacity mask.
* The pack animal comes without gear; its saddle (`ORRA-0436_PackAnimal_Saddle`) is cut to its back and shares its pivot.

### LOD advice for the animals

| Use | Setting |
|---|---|
| Standing still as scenery | Nanite on, thin parts keep area (`Preserve Area`) |
| Rigged later (skeletal mesh) | no Nanite needed: LOD1 50 %, LOD2 22 %, LOD3 8 % at screen sizes 0.35, 0.15, 0.05 |
| Birds and hare beyond 60 m | hide them; nobody reads them at that distance |
| School of fish | use `ORRA-0430_SmallFish_Single` as an instance and move it in the material; the ready-made school is for still water |
| Moth, butterfly, dragonfly, snails, shells | cull at 15 m |

The percentages are a starting point, not a measurement.

## Rules for the ruins

* **No story is told here.** The brief asks for a Brotherhood plaque, a mosaic, a memorial and an inscription without fixing what they mean. So the signs are abstract, the thirty glyphs have no sound and no key, the statue shows nobody in particular, and there is no text. Give them meaning in the story, not in the mesh.
* The mosaic shows a low sun over the sea and circles around a point. It names no body and shows no number of bodies on purpose.
* **One stone for all:** `M_BM_OldLimestone`. The vertex colour drives moss (G), dirt (B) and damp (R), so the same material looks different in every place.
* **What you can enter:** shelter 0444, house 0445, arch 0447, tunnel mouth 0450 (3 m, blocked), dome 0453, signal box 0454 (stair, gallery and lever room), stair 0458. Closed: annex 0459, door 0455, stone base of 0454.
* 0450 has a raw back and 0460 a raw rim: both belong into the ground.
* The slits of 0444 and 0453 look along +X, the direction of the fixed sun in the previews. Turn them to the sun of the map.

## What goes together

| Use | Pieces |
|---|---|
| Meridian line in the hills | 0443, 0444, 0452, 0453, 0449 |
| Old farm in the fields | 0445, 0446 with its parts, 0447, 0460 |
| Old line to the harbor | 0454, with the track of Batch_015 (0413 to 0415) |
| Archive or cave | 0450, 0455, 0456, 0441, 0442, 0457 |
| Research site | 0459, 0448, 0452 |
| Marsh and river | 0421 to 0423, 0427, 0429 to 0431 |
| Farms | 0433 to 0436, 0439, 0440 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0421_Shorebird | primary | 0.25 x 0.09 x 0.12 | one-off | 32,924 | 1 | under the body on the ground, looking along +X |
| ORRA-0422_MarshBird | primary | 0.62 x 0.17 x 0.87 | one-off | 27,474 | 1 | between the feet at ground level, looking along +X |
| ORRA-0423_RiverDuck | primary | 0.49 x 0.2 x 0.27 | one-off | 33,652 | 1 | under the body, looking along +X; on water, sink the model by 6 cm |
| ORRA-0424_Songbird | primary | 0.12 x 0.3 x 0.12 | one-off | 19,848 | 1 | top of the twig between the feet, looking along +X |
| ORRA-0425_Moth | primary | 0.06 x 0.09 x 0.02 | one-off | 13,674 | 1 | under the body on the surface it sits on, looking along +X |
| ORRA-0426_TwilightButterfly | primary | 0.08 x 0.12 x 0.07 | one-off | 11,860 | 1 | under the feet, looking along +X |
| ORRA-0427_Dragonfly | primary | 0.25 x 0.09 x 0.03 | one-off | 10,168 | 1 | centre of the body, 5 mm above the reed |
| ORRA-0428_CoastalCrab | primary | 0.19 x 0.22 x 0.06 | one-off | 23,932 | 1 | under the body on the ground, looking along +X (it walks along Y) |
| ORRA-0429_RiverFish | primary | 0.37 x 0.1 x 0.15 | one-off | 15,796 | 1 | centre of the body, looking along +X |
| ORRA-0430_SmallFishSchool | primary | 1.14 x 0.64 x 0.31 | one-off | 32,552 | 1 | centre of the school, swimming along +X |
| ORRA-0431_SnailShells | primary | 0.12 x 0.08 x 0.03 | one-off | 20,800 | 1 | centre of the group on the ground |
| ORRA-0432_Lizard | primary | 0.38 x 0.14 x 0.05 | one-off | 28,300 | 1 | between the feet at ground level, looking along +X |
| ORRA-0433_Hare | primary | 0.47 x 0.22 x 0.49 | one-off | 44,396 | 1 | between the feet at ground level, looking along +X |
| ORRA-0434_SmallFox | primary | 0.99 x 0.23 x 0.54 | one-off | 63,120 | 1 | between the feet at ground level, looking along +X |
| ORRA-0435_GrazingGoat | primary | 1.25 x 0.4 x 0.81 | one-off | 97,980 | 1 | between the feet at ground level, looking along +X |
| ORRA-0436_PackAnimal | primary | 2.18 x 0.64 x 1.57 | one-off | 106,292 | 1 | between the feet at ground level, looking along +X |
| ORRA-0437_TidepoolAnemone | primary | 0.2 x 0.17 x 0.07 | one-off | 18,060 | 1 | centre of the largest foot, 4 mm below the rock surface |
| ORRA-0438_ClamPair | primary | 0.06 x 0.08 x 0.06 | one-off | 3,996 | 1 | centre of the lower half on the ground |
| ORRA-0439_BirdNest | primary | 0.28 x 0.28 x 0.1 | one-off | 23,786 | 1 | centre of the bottom |
| ORRA-0440_BurrowEntrance | primary | 1.26 x 1.74 x 0.62 | one-off | 61,404 | 2 | centre of the mound at ground level; the hole faces -Y (Unreal: +Y) |
| ORRA-0441_ReliefPlaque | primary | 1.12 x 0.1 x 0.82 | one-off | 67,116 | 1 | centre of the back on the wall plane y = 0; the front faces -Y (Unreal: +Y) |
| ORRA-0442_SkyMosaic | primary | 2.72 x 0.11 x 1.92 | one-off | 30,292 | 1 | bottom centre of the picture on the wall plane y = 0; the front faces -Y (Unreal: +Y) |
| ORRA-0443_MeridianPillar | primary | 3.17 x 2.01 x 1.88 | one-off | 75,922 | 4 | centre of the steps at ground level |
| ORRA-0449_InstrumentCasing | primary | 1.2 x 0.87 x 1.86 | one-off | 12,234 | 4 | centre of the foot at ground level |
| ORRA-0451_FallenStatue | primary | 2.21 x 1.26 x 0.67 | one-off | 33,870 | 2 | centre on the ground; the piece is sunk 5 cm into the earth |
| ORRA-0452_SurveyMarker | primary | 0.64 x 0.69 x 0.85 | one-off | 34,444 | 1 | centre at ground level |
| ORRA-0455_SealedArchiveDoor | primary | 2.93 x 0.93 x 2.96 | one-off | 53,110 | 5 | centre of the back on the wall plane y = 0; the front faces -Y (Unreal: +Y), at ground level |
| ORRA-0456_GlyphPanel | primary | 1.58 x 0.8 x 1.7 | one-off | 123,278 | 2 | centre of the back at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-0457_RelicFragments | primary | 1.01 x 0.94 x 0.47 | one-off | 10,968 | 1 | centre of the standing foot at ground level |
| ORRA-0458_MemorialStair | primary | 3.98 x 3.27 x 1.69 | one-off | 176,116 | 8 | top edge of the stair, centre, at the lower ground level; you climb towards +Y (Unreal: -Y) |
| ORRA-0444_ObservationShelter | primary | 4.74 x 5.13 x 3.83 | one-off | 202,994 | 28 | centre of the round floor; the door faces -Y (Unreal: +Y), the slit looks along +X at the sun |
| ORRA-0448_SolarCollector | primary | 4.6 x 4.17 x 2.18 | one-off | 34,836 | 3 | centre of the stand at ground level; the collectors face -Y (Unreal: +Y) |
| ORRA-0450_UndergroundEntrance | primary | 6.22 x 4.83 x 4.05 | one-off | 165,388 | 11 | middle of the portal at ground level on the front plane of the bank; the front faces -Y (Unreal: +Y) |
| ORRA-0453_ObservatoryDome | primary | 8 x 6.71 x 5.6 | one-off | 298,926 | 39 | centre of the round floor; the door faces -Y (Unreal: +Y), the slit looks along +X at the sun |
| ORRA-0454_SignalTower | primary | 5.4 x 8.86 x 7.67 | one-off | 411,514 | 32 | centre of the stone base at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-0459_ResearchAnnex | primary | 9.3 x 5.92 x 6.07 | one-off | 440,872 | 9 | centre of the plan at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-0445_HouseShell | primary | 8.83 x 6.54 x 5.03 | one-off | 349,726 | 22 | centre of the plan at floor level; the door faces -Y (Unreal: +Y) |
| ORRA-0446_RubbleKit_Heap | primary | 3.35 x 2.6 x 1.22 | one-off | 41,106 | 3 | centre on the ground |
| ORRA-0447_BrokenArch | primary | 6.05 x 2.3 x 4.79 | one-off | 73,200 | 9 | middle of the opening at ground level; you walk through along Y |
| ORRA-0460_BuriedFoundation | primary | 6.8 x 5.2 x 1.26 | one-off | 51,072 | 6 | centre at the level of the old floor; the bank rises towards +Y (Unreal: -Y). Its rim lies 5 cm below z = 0 |
| ORRA-0436_PackAnimal_Saddle | companion | 1.59 x 0.68 x 0.97 | one-off | 16,448 | 3 | same pivot as ORRA-0436_PackAnimal: put both at the same place |
| ORRA-0424_Songbird_NoTwig | companion | 0.12 x 0.05 x 0.12 | one-off | 19,760 | 1 | point between the feet; put it on the top of a branch 1 cm thick |
| ORRA-0426_TwilightButterfly_Closed | companion | 0.08 x 0.03 x 0.09 | one-off | 11,860 | 1 | under the feet, looking along +X |
| ORRA-0427_Dragonfly_NoReed | companion | 0.08 x 0.09 x 0.02 | one-off | 9,784 | 1 | centre of the body, 5 mm above the surface it sits on |
| ORRA-0430_SmallFish_Single | companion | 0.08 x 0.01 x 0.03 | one-off | 1,252 | 1 | centre of the body, looking along +X |
| ORRA-0438_ClamHalf | companion | 0.04 x 0.08 x 0.02 | one-off | 1,968 | 1 | centre on the ground |
| ORRA-0439_BirdNest_Empty | companion | 0.29 x 0.28 x 0.11 | one-off | 22,070 | 1 | centre of the bottom |
| ORRA-0441_ReliefPlaque_Blank | companion | 1.12 x 0.1 x 0.82 | one-off | 62,564 | 1 | centre of the back on the wall plane y = 0; the front faces -Y (Unreal: +Y) |
| ORRA-0451_FallenStatue_Plinth | companion | 1.59 x 1.57 x 1.5 | one-off | 39,904 | 3 | centre at ground level |
| ORRA-0446_RubbleKit_WallStump | companion | 2.62 x 1.31 x 1.44 | one-off | 11,856 | 3 | centre at ground level |
| ORRA-0446_RubbleKit_CornerStump | companion | 2.23 x 2.5 x 1.72 | one-off | 21,322 | 4 | middle of the corner at ground level |
| ORRA-0446_RubbleKit_Scatter | companion | 2.86 x 2.01 x 0.29 | one-off | 7,190 | 0 | centre at ground level |
| ORRA-0446_RubbleKit_SlopeAgainstWall | companion | 3.46 x 1.56 x 1.43 | one-off | 34,170 | 1 | middle of the flat side at ground level |

### Notes per asset

* **ORRA-0421_Shorebird**: Small shorebird sitting on the ground, 0.26 m from bill to tail. The legs are folded under the feathers and not modelled.
* **ORRA-0422_MarshBird**: Tall marsh bird standing, 0.88 m high.
* **ORRA-0423_RiverDuck**: River duck resting with folded wings, 0.50 m long. The legs are hidden under the body and not modelled, so the same mesh works on land and on water.
* **ORRA-0424_Songbird**: Small forest bird on a pale twig with a few leaves, 0.14 m from bill to tail.
* **ORRA-0425_Moth**: Moth resting with open wings, span 8.5 cm. Put it on a wall or a trunk: the flat side is z = 0.
* **ORRA-0426_TwilightButterfly**: Large butterfly with wings raised by 38 degrees, span 13 cm.
* **ORRA-0427_Dragonfly**: Dragonfly with open wings on a dry reed, body 7.5 cm, span 9.5 cm. The skin of the wings is partly transparent (alpha).
* **ORRA-0428_CoastalCrab**: Shore crab, shell 11 cm wide, 22 cm over the legs, one claw larger than the other.
* **ORRA-0429_RiverFish**: River fish, straight neutral pose, 0.37 m long, with all fins modelled.
* **ORRA-0430_SmallFishSchool**: School of 26 small fish in 1.2 x 0.7 x 0.45 m, each with its own size, direction and bend. UV2 holds the swing of the tail (x) and a phase per fish (y) for a swimming movement in the material.
* **ORRA-0431_SnailShells**: Seven empty snail shells of different size and shape within 12 cm.
* **ORRA-0432_Lizard**: Lizard lying flat, 0.38 m with the tail.
* **ORRA-0433_Hare**: Hare sitting upright, 0.49 m to the ear tips.
* **ORRA-0434_SmallFox**: Small fox, standing, 1.0 m with the tail, 0.36 m at the shoulder.
* **ORRA-0435_GrazingGoat**: Goat-like grazing animal with the head at the ground, 0.75 m at the shoulder.
* **ORRA-0436_PackAnimal**: Sturdy pack animal without gear, 1.32 m at the shoulder.
* **ORRA-0437_TidepoolAnemone**: Three open anemones and a closed one, 6 to 12 cm wide with their feelers.
* **ORRA-0438_ClamPair**: Open clam, 10 cm wide: one half on its back, the other upright on the hinge.
* **ORRA-0439_BirdNest**: Woven nest, 25 cm wide and 8 cm high, with three speckled eggs.
* **ORRA-0440_BurrowEntrance**: Turf mound with the entrance of a burrow, 1.7 x 1.2 m, 0.4 m high. The hole is modelled 0.5 m deep and lies above the ground, so the landscape needs no hole.
* **ORRA-0441_ReliefPlaque**: Wall plaque 1.12 x 0.82 m with an abstract sign: two open rings that hold each other above a level line. The sign was drawn for this file; it is a proposal, not canon.
* **ORRA-0442_SkyMosaic**: Wall mosaic 2.72 x 1.92 m with frame: four wanderers on their circles, a meridian line and the low sun over the sea. Parts are lost.
* **ORRA-0443_MeridianPillar**: Square pillar on two steps, broken 1.7 m above the ground, its upper part lying beside it. About 3.4 x 2.2 m.
* **ORRA-0449_InstrumentCasing**: Empty housing of an old sky instrument on an iron fork, 1.9 m high. Lenses and works are gone.
* **ORRA-0451_FallenStatue**: Upper part of a cloaked stone figure lying on its back, about 1.3 m long. It shows nobody in particular.
* **ORRA-0452_SurveyMarker**: Granite post 0.8 m high with a bronze measuring plate on top.
* **ORRA-0455_SealedArchiveDoor**: Closed bronze double door in a stone frame, 2.84 x 2.9 m, barred and sealed. Scenery only: it does not open.
* **ORRA-0456_GlyphPanel**: Upright slab 1.6 m high with thirty invented characters. They have no sound, no meaning and no key.
* **ORRA-0457_RelicFragments**: Foot of a painted jar with eleven sherds, a rim piece and a handle, 1.1 m across.
* **ORRA-0458_MemorialStair**: Six worn steps, 2.6 m wide, 0.96 m high, between cheek walls with a carved band.
* **ORRA-0444_ObservationShelter**: Round stone hut, 4 m wide, 3.7 m high, with a bench and a sighting pedestal. A quarter of the corbelled roof has fallen in. You can walk in.
* **ORRA-0448_SolarCollector**: Iron stand with three water collectors, 3.6 x 4 m with the panel that has slipped off.
* **ORRA-0450_UndergroundEntrance**: Stone front 6 m wide, 3.6 m high. The passage behind it is 1.8 x 2.35 m and ends after 3 m under a fall of stones. Put it into a bank or a cliff: the back is raw.
* **ORRA-0453_ObservatoryDome**: Stone drum 5.7 m wide with the iron ribs of a copper dome, 5.5 m high. Many sheets are gone. You can walk in.
* **ORRA-0454_SignalTower**: Signal box on a stone base, 7.6 m high with its signal post. Stair, gallery and the room with the levers can be walked; the base is closed.
* **ORRA-0459_ResearchAnnex**: Boarded-up measuring house, 8.4 x 4.6 m, 3.3 m high. Outside only: there is no room inside.
* **ORRA-0445_HouseShell**: Roofless house, 7.0 x 5.2 m outside. The gable with the hearth stands 4.7 m high, the other end has come down. You can walk in through the door.
* **ORRA-0446_RubbleKit_Heap**: Heap of fallen masonry, 2.9 x 2.1 m, 0.8 m high.
* **ORRA-0447_BrokenArch**: Gate with a clear width of 3.2 m. The arch stops a little past the crown, the right pier is a stump. 5.1 m wide, 4.7 m high.
* **ORRA-0460_BuriedFoundation**: Two footings, a floor and a doorstep that the rain has washed out of a low bank. 6.8 x 5.2 m, up to 1 m high. The earth is part of the mesh; blend its rim into the landscape.
* **ORRA-0436_PackAnimal_Saddle**: Pack saddle for the pack animal: blanket, pad, two cross trees with side boards, girths, breast strap and breeching. Shaped on the animal's own surface, so it fits without adjusting.
* **ORRA-0424_Songbird_NoTwig**: The same bird without the twig, for your own branches and railings.
* **ORRA-0426_TwilightButterfly_Closed**: The same butterfly with its wings folded together over the back.
* **ORRA-0427_Dragonfly_NoReed**: Without the reed.
* **ORRA-0430_SmallFish_Single**: One fish of the school, straight, 8 cm. For your own schools with instancing or Niagara.
* **ORRA-0438_ClamHalf**: Single half with the outside up.
* **ORRA-0439_BirdNest_Empty**: Nest without eggs.
* **ORRA-0441_ReliefPlaque_Blank**: The plaque without a sign, for an emblem of your own.
* **ORRA-0451_FallenStatue_Plinth**: Plinth with the broken hem of the figure still standing on it. Put the fallen part beside it.
* **ORRA-0446_RubbleKit_WallStump**: End of a broken wall, 2 m long, 0.5 m thick, falling from 1.4 to 0.3 m.
* **ORRA-0446_RubbleKit_CornerStump**: Corner of two broken walls, 1.6 x 1.85 m.
* **ORRA-0446_RubbleKit_Scatter**: Single stones over 3 x 2 m, for the edge of a heap. No collision: too low to matter for a walking player.
* **ORRA-0446_RubbleKit_SlopeAgainstWall**: Half heap that leans with its flat side (y = 0) against a wall, 3.2 m wide, 1 m high.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_Anemone | 0.1 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClamShell | 0.1 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_DragonflyWing | 0.06 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_EggShell | 0.03 | 512 px |  |
| M_BM_Eyes | 0.02 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_Horn | 0.1 | 512 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_OldLimestone | 2.0 | 2048 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedRelicWare | 0.9 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RushCord | 0.25 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SignPaintGreen | 1.0 | 1024 px |  |
| M_BM_SkinButterfly | 0.1029 | 1024 px |  |
| M_BM_SkinCrab | 0.4474 | 1024 px |  |
| M_BM_SkinDragonfly | 0.0783 | 1024 px |  |
| M_BM_SkinFox | 1.3293 | 1024 px |  |
| M_BM_SkinGoat | 1.9427 | 2048 px |  |
| M_BM_SkinHare | 0.8608 | 1024 px |  |
| M_BM_SkinLizard | 0.4503 | 1024 px |  |
| M_BM_SkinMarshBird | 0.8499 | 1024 px |  |
| M_BM_SkinMoth | 0.075 | 1024 px |  |
| M_BM_SkinPackBeast | 3.6696 | 2048 px |  |
| M_BM_SkinRiverDuck | 0.6353 | 1024 px |  |
| M_BM_SkinRiverFish | 0.3381 | 1024 px |  |
| M_BM_SkinShorebird | 0.3102 | 1024 px |  |
| M_BM_SkinSmallFish | 0.0702 | 512 px |  |
| M_BM_SkinSongbird | 0.1731 | 1024 px |  |
| M_BM_SkyMosaic | 2.4 | 2048 px |  |
| M_BM_SnailShell | 0.04 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 44 passed clean, 9 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0425_Moth: texel_density: M_BM_Eyes: 2.95x the density its 0.02 m tile implies
* ORRA-0426_TwilightButterfly: texel_density: M_BM_Eyes: 2.44x the density its 0.02 m tile implies
* ORRA-0428_CoastalCrab: degenerate_triangles: 6 of 23932 triangles have (near) zero area
* ORRA-0433_Hare: texel_density: M_BM_Eyes: 0.453x the density its 0.02 m tile implies
* ORRA-0434_SmallFox: texel_density: M_BM_SkinFox: 0.292x the density its 1.3293 m tile implies
* ORRA-0435_GrazingGoat: texel_density: M_BM_SkinGoat: 0.277x the density its 1.9427 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies
* ORRA-0436_PackAnimal: texel_density: M_BM_SkinPackBeast: 0.282x the density its 3.6696 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies
* ORRA-0436_PackAnimal_Saddle: pivot: origin is 0.656 m outside the bounds
* ORRA-0436_PackAnimal_Saddle: texel_density: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies
* ORRA-0426_TwilightButterfly_Closed: texel_density: M_BM_Eyes: 2.44x the density its 0.02 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, materials and frame time are untested there.
* **No animal is rigged or animated.** An animal that stands perfectly still is noticed after a few seconds. Use them far off, asleep or for a moment, until there is a rig.
* The coat of the mammals is a painted surface with a few tufts of real geometry, not a hair system. Closer than about 2 m it looks smooth.
* The large ruins are heavy (up to about 430,000 triangles) because every stone is a separate body. They are meant for Nanite. Without Nanite they need LODs before they can be used.
* The broken window panes use the translucent glass of the kit: no Nanite on that part, and it costs overdraw.
* Doors, gate leaf, signal arms, levers and the wind cup do not move.
* The collision of the ruins follows walls, steps and floors. Loose stones, ivy, fallen sheets and glass have none.
* Rubble and weeds are part of the meshes. When you place the same ruin twice, turn it and cover one side.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0444_ObservationShelter`, `0445_HouseShell`, both stumps of `0446_RubbleKit`, `0447_BrokenArch`, `0450_UndergroundEntrance`, `0453_ObservatoryDome`, `0454_SignalTower`, `0459_ResearchAnnex` and `0460_BuriedFoundation`: the ruin walls now have a rubble core between the two faces, so far less light comes through the joints. In `0450` the paving of the passage now runs under the side walls. Origin, size, connection points, collision and material names are unchanged.
* `0427_Dragonfly` and `0427_Dragonfly_NoReed`: the eyes are closed at the back and sit on the head; before, they were open half shells that stood off it. `0428_CoastalCrab`: the eyes now stand on stalks that grow out of the shell and sit in a cup; before, the shell had torn faces and small holes in front of them; the texture `T_BM_SkinCrab` was made again to fit. Origin, size, connection points, collision and material names are unchanged.
* `0458_MemorialStair`: the stone ball on the end of the right wall and the coping stones now rest on the wall; before, the ball hung 3 cm above it. `0454_SignalTower`: the two signal wires no longer lie in each other. Origin, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: one stone of `0442_SkyMosaic`, a floor board of `0445_HouseShell`, the lid of `0449_InstrumentCasing`, the sill plate of `0453_ObservatoryDome`, a stay of `0448_SolarCollector`, rail and root of `0450_UndergroundEntrance`, the bar of `0455_SealedArchiveDoor` and boards of `0454_SignalTower` (10 to 18 mm). The two arms of the signal tower turn on an axle in the post, and their wires end on a crank. The spokes of the graduated arc of `0449_InstrumentCasing` start at the axle, and its marks touch the arc. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0449_InstrumentCasing` 26 mm lower, `0450_UndergroundEntrance` 12 mm less deep.
