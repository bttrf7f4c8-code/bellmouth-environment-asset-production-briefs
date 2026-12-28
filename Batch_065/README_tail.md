## Moving parts

Everything else is static. Angles are Blender angles; the part was turned in steps of 5 degrees and compared with the fixed mesh.

| Part | Movement | Free range |
|---|---|---|
| `1905 PassengerFerry_RopeHauled_Ramp` on `hinge_a` / `hinge_b` | about Y | 80 degrees up to 15 degrees down |
| `2405 PassengerFerry_StormDoor` on `cabin door` | about Z | 85 to 180 degrees (opens outwards, against the wall) |

Wheels, rudders, levers, switch blades, blinds, curtains, hoods, sheets and sails do not move; they are part of their meshes.

## Materials to set up by hand

* **Tinted instances.** These use the textures of another material with the colour multiplied (linear). Make each a Material Instance with one colour parameter. The same table for all batches is `shared/MATERIAL_TINTS.csv`.

| Instance | Textures of | Multiply by | Used for |
|---|---|---|---|
| `M_BM_TimberWeathered_Tarred` | `M_BM_TimberWeathered` | 0.26, 0.24, 0.23 | tarred boards, posts and sleepers (1905, 2401, 2402, 2405, 2406, 2407, 2408, 2409, 2410, 2411, 2413, 2414, 2415, 2418, 2420, 2901, 2902, 2903, 2904, 2905, 2906, 2907, 2908, 2911, 2912, 2916, 2918, 2920) |
| `M_BM_PineRaw_Seasoned` | `M_BM_PineRaw` | 0.76, 0.84, 1.00 | newer softwood boards and repairs (1901, 1907, 1911, 1918, 2401, 2402, 2411, 2418, 2901, 2902, 2903, 2904, 2905, 2906, 2907, 2908, 2909, 2910, 2911, 2912, 2913, 2914, 2915, 2916, 2917, 2918, 2919, 2920) |
| `M_BM_SailCanvas_Oiled` | `M_BM_SailCanvas` | 0.84, 0.77, 0.60 | oiled canvas: blinds, hoods, covers (1919, 1920, 2401, 2404, 2405, 2406, 2407, 2419, 2904, 2907) |
| `M_BM_WaxedCanvas_Tarred` | `M_BM_WaxedCanvas` | 0.50, 0.50, 0.52 | dark tarred sheets (2402, 2403, 2406, 2408, 2411, 2418, 2909, 2916, 2918, 2920) |
| `M_BM_SailTanned_NewPatch` | `M_BM_SailTanned` | 1.55, 1.75, 1.80 | new cloth in the old sail (2905) |
| `M_BM_LinenClay_CarpetGreen` | `M_BM_LinenClay` | 0.42, 0.60, 0.46 | green cloth (1919) |

* **Water inside hulls.** The floating open boats (1905, 1907, 1908, 2406, 2407, 2907, 2908) reach below the waterline: mask the water surface inside them.
* **Glass** has the slot `M_BM_PaneGlass`: use a translucent material and switch Nanite off for this slot. **Water** in drain and gutter (2413, 2414) has the slot `M_BM_WaterFilm`.
* **Leaves, grass and straw** use the shared atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). **Cloth** is modelled with two sides and real thickness.
* **Wet places** are painted in the red channel of the vertex colour (green moss, blue grime, alpha random). Without the wetness function of `UNREAL_IMPORT.md` the V5 pieces look drier than meant.

## Pictures

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Boats are shown at a stand-in water surface. The `_assembly_*.png` pictures join the finished meshes; ground, water, quay walls and loose grass are stand-ins and not part of the delivery, and some plain modules in them come from Batch_015.

## Rebuild

`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests

All in Blender, on the finished FBX files unless said otherwise. `tools/` is the folder beside the batches.

* **Re-import:** 67 files read back and compared with the manifest, 0 errors (`validation/validation_report.md`). The warnings that remain are listed below.
* **Orientation:** 67 of 67 meshes face outwards.
* **Joints:** `joints.json` lists 43 joints: track, curve, switch and platform against each other and against ORRA-0412 to 0415 of Batch_015 and the versions of Batch_024. The end planes meet within 10 mm.
  One difference is hidden: the filling under the paving of 2412 lies 4 cm lower than in the other platforms, because a drain channel runs there. Paving and front edge line up.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: 15 of 15 pieces with a floor (ferries, riverboats, platforms, pavilions, shelters) have no part of the floor that cannot be reached (`walk_floors.json`).
  The test has no slope limit, starts on the floor of the piece itself and does not replace a walk in Unreal.
* **Moving parts:** turned in steps of 5 degrees against the fixed mesh, see "Moving parts".
* **Faces in the same plane:** none larger than 6 cm2 except two spots (27 and 14 cm2) between boards inside the cabin roof of 2905, which can hardly be seen: only narrow slits lead there. The others are mostly brass corners and nails of 2 cm2.
* **Loose parts:** `python Batch_065/loose_parts.py` lists every part that touches nothing. What is left are leaves, straw, ballast stones, setts and floor stones with an open joint, and things that stand on the ground beside the piece on purpose.
* **Threshold** of 1918: the tool reports a slit 4 to 9 cm below the floor between van and platform. The loading plate of the van covers it.
* **Collision hulls:** 914 faces looked at, none with an inward corner. **Wood grain:** no long part with the grain across it.

Warnings that remain on purpose:

* Thin ropes and cords have 2 to 5 times the normal texel density (22 pieces).
* The pivot of the three rail carriages (1918, 2418, 2918) lies 0.26 m under the mesh: it is on the ground between the rails, as in ORRA-0418.
* About 1 % of the triangles of eight pieces (rod ends, spindles) have no area in the texture; ten pieces have a few triangles without area.
* `1905 PassengerFerry_RopeHauled_Rope6m` has no collision.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, Nanite, wetness, glass, water masks and frame cost are untested there.
* **Heavy pieces:** 2905 (90,000), 2916 (88,000), 1907 (88,000), 1918 (87,000), 2418 (85,000), 1916 (84,000), 2907 (84,000), 2405 (84,000), 1905 (84,000), 2918 (82,000). Use Nanite; as ordinary static meshes they need reduced LODs.
* **Many materials:** 2920 has 16 slots, 2405, 2905, 2916 have 15. Do not scatter them.
* **1907 has a table in the middle** that leaves 0.41 m on each side. Each half of the boat is reached from its own deck; nobody walks from end to end. The boat is moored by poles on its +Y side, the boarding plank is made for the starboard bow only.
* **2413 and 2414 reach below the ground** (floor slabs and gutter): press the landscape down a little there.
* **V6 pieces are recognisable.** Each repair is a single event (patched sail, short rails, odd wheel, door used as a board): at most one of a kind in a view, between plain pieces.
* Hulls, davits, props, brackets, tie rods and chains were sized by eye. They are looks, not calculations. The boats show no engine and make no statement about one.
* Thin parts (ropes, chains, louvres, spindles) may shimmer in the distance.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* Track pieces `1913`, `1914`, `1915`, `2413`, `2414`, `2415`, `2913`, `2914`, `2915`: the sawn end of the rail is closed over its whole height; before, the web was open. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2404_PushCart_GlassCase`: the gutter on the two short sides of the roof now has its full thickness all along; before, it was pinched to nothing in the middle. The roof boards close with the edge of the roof. The piece is up to 8 mm smaller at the corners of the gutter; origin, collision and material names are unchanged.
