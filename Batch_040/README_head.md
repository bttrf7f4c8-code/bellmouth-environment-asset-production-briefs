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
* **Fur, down and feathers are thin spikes of real geometry over a painted coat.** Closer than about 2 m the coats look smooth between the spikes.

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
| Standing still as scenery | Nanite on, thin parts keep area (`Preserve Area`) |
| Rigged later (skeletal mesh) | LOD1 50 %, LOD2 22 %, LOD3 8 % at screen sizes 0.35, 0.15, 0.05 |
| Birds, hares and cubs beyond 60 m | hide them |
| Schools `0930` and `1430` | instance `ORRA-0930_Fry_Single` or `ORRA-1430_ShoalFish_Single` and move them in the material (UV2: x = swing of the tail, y = phase) |
| Insects, small crab, shells, clams | cull at 15 m |

The percentages are a starting point, not a measurement.
