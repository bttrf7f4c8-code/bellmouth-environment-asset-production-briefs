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
