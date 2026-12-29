## Materials to set up by hand
* `M_BM_LampGlass`, `M_BM_PaneGlass` (lamps, windows, glass roofs): no textures, need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* The glow slot of the lamps is emissive and has no texture. Drive it with a parameter so that lamps can be switched.
* Cloth (awnings, canopies, sails, boat covers) has thickness and does not need Two Sided. It does not move.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; water, paving, the quay and the ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** the tram island 0912 and its ramp, the cart ramp of the cargo platform 1412 and the hut 1420 were checked with the walk checker of Tool Q against the finished files, once on the collision
  hulls and once on the visible mesh: 4 of 4 pass. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds every piece facing outward (`validation/orientation_report.json`).
* **Files:** every FBX was imported again into an empty Blender scene. Results per piece are in `validation/`.

## Decisions for the project
* **Do boats in Orra burn fuel?** The harbour pictures show smoking ships, so `1405` is built as a steam ferry with a funnel. No smoke is included. If the answer is no, use the launch `0905` instead.
* **How the tram is powered:** the street picture shows an overhead wire, so the tram has a collector pole. Wire and masts are not part of this batch.
* What pulls the large wagons is not in the brief, so there is no harness.
* The line map on `1417` is a decoration. It does not show the real layout of Bellmouth.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Wheels, rudders, booms, tongues and levers are part of their mesh, no rig, no sockets for seats.
* **Water shows inside open boats** (`0905` to `0908`, `1406`, `1408`) unless it is masked in Unreal.
* **Collision is coarse on vehicles:** cabins, deck houses and the tram saloon are closed blocks, although one can look inside.
* **Triangle counts** above 90,000: see the table below. They count on Nanite; the pieces with glass need the split described above.
* **Loads and stability** were checked for plausible proportions only, nothing was calculated.
* **1415:** the crossover is one 12 m piece and only fits straight, level street.
* Thin parts (rigging, chains, glazing bars) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0906_Dory_FlatBottom`, `0907_CanopyPunt_CrateLoad` and `1407_CargoBarge_HoopedCover`: the grain of the bottom boards now runs along each board; before, it ran across. Origin, size, connection points, collision and material names are unchanged.
* `1407_CargoBarge_HoopedCover`: the canvas no longer sags into the coaming, whose edge showed through it. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: parts of nineteen carts, boats and stations (9 to 52 mm): among them the thwarts of `0906_Dory_FlatBottom`, `0907_CanopyPunt_CrateLoad` and `1408_PullingGig_SixOars`, ropes, seats and brass of `1405_SteamFerry_TwoDecks`, the inner planking and the cargo of `1406_Workboat_LoadingBoom`, hoops and fenders of `1407_CargoBarge_HoopedCover`, the tie irons of `1416_StationCanopy_Butterfly` and the brake blocks of `1418_StreetTram_GreenCream`. The canopy of `0907_CanopyPunt_CrateLoad` lies on its poles and bent bars, and the slats of the tram benches lie on their brackets. The shelf brackets of `1404_StallWagon_CounterAwning` sit on the uprights now. Four lanterns that hung or stood in the air have a hold: in `0905_FerryLaunch_GreenHull` (10 cm below the roof), `1406_Workboat_LoadingBoom` (it stands on the roof), `1402_TiltWagon_CanvasHoops` and `1417_LineBoard_TwoSided`. The others are `0901_HandTruck_ToePlate`, `0905_FerryLaunch_GreenHull`, `0910_YokeRudder_LiftOut`, `0917_TramStopPole`, `1402_TiltWagon_CanvasHoops`, `1409_SweepTrestle_TenOars`, `1410_ShipRudder_OnBaulks`, `1412_CargoPlatform`, `1419_PlatformTrolley_Long` and `1420_TrailHut_Veranda`. The planking of `0905_FerryLaunch_GreenHull`, `1405_SteamFerry_TwoDecks`, `1406_Workboat_LoadingBoom` and `1408_PullingGig_SixOars` left the hull open beside the keel (up to 40 cm on each side, seen from below only); a garboard strake closes it now. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0907_CanopyPunt_CrateLoad` 6 mm lower, `0910_YokeRudder_LiftOut` 14 mm lower, `1406_Workboat_LoadingBoom` 10 mm less deep, `1407_CargoBarge_HoopedCover` 96 mm less deep, `1412_CargoPlatform` 10 mm deeper, `1420_TrailHut_Veranda` 4 mm lower.
