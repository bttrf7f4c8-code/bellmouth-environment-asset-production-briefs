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
