## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The white figure is 1.75 m tall, the cube 1 m. Fixed parts are shown with their
moving parts in place. The `_assembly_*.png` pictures join the finished meshes by their connection points; plain walls, floors and thin posts in them are stand-ins and not part of
the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
All tests ran in Blender or on the FBX files, none in Unreal.
* **File check:** every FBX was read back and compared with the manifest (names, size, materials, UV areas, collision hulls, normals). 67 pieces pass without a
  remark, 14 with one, none fails. Remarks: the pivot lies outside the mesh in 1524 end (3.18 m, on purpose: same corner as its bay), 1530, 1531, 2031 and 2531 (2 to 10 cm); the rope
  texture is 2 to 2.7 times finer than its nominal size in seven pieces; 3 of 43 end vertices of 2025 and 7 of 1,313 of 2526 do not
  meet their neighbour exactly.
* **Face directions:** 81 of 81 meshes show no part from the wrong side.
* **Views from the street and from the walkable floor:** no holes in pieces seen from the front. Stairs, chimneys and balconies are open where they touch the wall, roof bays where
  the next bay or the end piece follows; from there you look into them.
* **Bay joints:** 18 bays were set against themselves and measured (`joints.json`): 16 meet within 1 mm. 2526 meets within 1 mm except for a few points inside the roof
  build-up (up to 61 mm, not visible from outside). 2537 has shingles at one end and copper at the other, a step of up to 31 mm that shows from close by. 1528, 2024, 2525 and 2528 have different ends on purpose (sockets, valley and crest, old and new parapet, log and copper) and were judged from pictures.
* **Next to Batch_008:** the upper surface of 2021, 2521 (front), 2025, 1525, 2525, 2037 and 2537 lies within 25 mm (median) of the older bay beside it. The rear slopes of 2521 and
  2526 do not follow the old bays, see the weak points.
* **Walking:** a body 0.72 m wide and 1.92 m tall reaches every floor of the 19 pieces that can be entered, once with the collision hulls and once with the visible mesh.
* **Thresholds:** 15 door and gallery openings were tested for open slits under the threshold and missing floor behind it. Six are still listed by the tool and were looked at: 1535,
  1539, 2535 and 2536 dock onto your house wall, which closes the view behind them; the openings of 2037 and 2537 lie on the bay line, where the next bay is missing in the file. With two
  bays side by side nothing is open there.
* **Loose parts:** each piece was searched for parts that touch nothing. What is left over 5 mm: wall plates and ledgers that lie on your house wall, single leaves and flowers (up to
  6 cm from the stem), and hidden joints under roof coverings and floor boards (up to 14 mm).
* **Wood grain:** 16 of 507 flat boards have the grain across their longest side. They are short boards in the tips of gables and three-cornered wedges; all were looked at and are right.
* **Pictures:** every preview and close-up was looked at, faults that showed were corrected and the piece was rendered again.

## Known weak points
* Nothing here has been seen in Unreal.
* **Loads are designed by eye and rule of thumb.** Riser, going, rail height and headroom were checked, strength was not calculated. The mended pieces are meant to look mended;
  they are not a guide for real repairs.
* **2038:** the open leaf ends 1.55 m above the walk. It must stand over the street side or over planting, not over a path.
* **2521:** the rear eave lies 1.5 m higher than the front eave. A house with this roof needs its own rear gutter height.
* **2521 end:** the raking shores need 2.1 m of free ground beside the gable and a wall head 3.0 m above the floor.
* **2526:** the rear slope is straight and lies up to 0.6 m below the bow of 0026. A bay of one beside a bay of the other shows that step at the rear.
* **2523:** slate in front, shingles behind. Turned by 180 degrees for the other end, the coverings swap sides along the ridge. Use one such end per roof if that disturbs.
* **1523, 1526:** the inner supports (arcade, posts) are not included; the assembly pictures use stand-ins.
* **Plants** (1525, 1527, 1535, 1536, 1538, 1540) are fixed geometry without wind movement.
* Long rows of the same roof bay repeat the same tiles and patches. Break them up with chimneys, vents, lanterns and bays of the older batches.
* The moving leaves and lids have simple box collision. A leaf that moves in the game needs its own movable actor.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2024_SawtoothRoof_CurvedCopper4m`: the storm panels of the window band now have an inner side. `2026_CurvedSlateRoof_SweptGableEnd` and `2526_CurvedSlateRoof_ScarfedBowEnd`: the end of the ridge roll is closed; in `2526` the gable wall now reaches the roof boards on the straight side, and a lining closes the joints of the loading door. `2032_RoofLantern_StormDome`: the drum has an inner wall. `2533_ChimneyStack_LeaningRebuilt`: the cowl has an underside. Origin, size, connection points, collision and material names are unchanged.
* `2024_SawtoothRoof_CurvedCopper4m`: a timber core under the lead of the ridge closes a line of light. `2533_ChimneyStack_LeaningRebuilt`: the mortar now reaches the cap of the chimney. Origin, size, connection points, collision and material names are unchanged.
* `2526_CurvedSlateRoof_ScarfedBow4m`: both ends of the ridge now have the same shape and height, so the roll runs on without a step when bays follow one another. Origin, size, connection points, collision and material names are unchanged.
