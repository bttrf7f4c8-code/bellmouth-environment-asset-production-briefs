# Handoff: Orra / Bellmouth, Batch_065 (vehicles and travel: waiting and serving, wet coast, old and repaired)

**What this is.** 60 catalog rows: ORRA-1901 to 1920 (V4, stationary service or waiting), ORRA-2401 to 2420 (V5, wet-weather coastal finish) and ORRA-2901 to 2920 (V6, older repaired working configuration): carts, wagons, barrows, ferries, skiffs, riverboats, rowboats,
oars, rudders, pallets, platforms, track, switches, pavilions, timetables, rail vehicles, luggage trolleys and trail shelters. 67 meshes: 60 primary, 7 companions. V1 of the same subjects is in Batch_015, V2 and V3 in Batch_024.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the tables in `README.md`.
1. Lay a line of track along X: `ORRA-0413`, `ORRA-2413`, `ORRA-2913`, `ORRA-2415`, and on its branch `ORRA-2414` and `ORRA-1914`. Every piece starts on the `end` point of the one before. Put `ORRA-1913` at the end. Look for steps at the rail joints. Press the landscape down 7.5 cm under the drain of 2413.
2. Put `ORRA-0412`, `ORRA-1912`, `ORRA-2412` and `ORRA-2912` side by side as one platform, the track centre line 2.50 m in front of their middle. Put 1916, 2416 or 2916 and a timetable on them at 0.80 m; the pavilions are 5.5 to 6.1 m long over all, so two modules belong under each.
3. Put 1918, 2418 and 2918 on the track, 4.33 m apart, with the loading plate from the floor of 1918 to the platform.
4. Float 1905, 1907, 2405, 2407 and 2905 with z = 0 on the water. Mask the water inside the open hulls. Put the ramps, the rope, the shore post, the boarding plank and the storm door on their points and turn them through the ranges of the table "Moving parts". Mind the sign: +30 degrees in Blender is -30 degrees of yaw in Unreal.
5. Walk over the decks of the ferries and through 1907 and 2407 with the real player capsule, over the three platforms, up the stair of 1912, and into the pavilions and the shelters 1920, 2420 and 2920.
6. Set up glass, water, leaves and the tinted instances. Compare colours with the pictures.
7. Profile the station and the harbour with the heavy pieces named at the end of `README.md`, with Nanite on.
8. Compare with `previews/_assembly_*.png`: ferry_landing, halt_waiting, trail_market, harbour_rain, halt_rain, halt_old, shore_old.

**Checked.** In Blender only: every FBX was read back and compared with the manifest, surfaces face outwards, the joints of track and platforms were measured, also to Batch_015, the ramps and the storm door were turned, a body of player size
was moved over the decks, platforms, pavilions and shelters. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, water masks, wetness, glass, light and frame cost.
