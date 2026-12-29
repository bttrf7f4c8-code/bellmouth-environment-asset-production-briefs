# Batch_024 - Vehicles and travel: compact and larger versions

Catalog rows **ORRA-0901 to ORRA-0920** (variant V2, compact low-capacity form) and **ORRA-1401 to ORRA-1420** (variant V3, larger communal form): 40 assets and two companion
pieces. They are the small and the large sister of the vehicle set `ORRA-0401` to `0420` (Batch_015).

Each has its own structure, none is a scaled copy: the small rudder has a yoke, the large one lies on baulks in a yard; the small wagon is pulled by a child, the large one has a canvas tilt.
The set follows the project owner's concept pictures: green and cream street tram with its track in dark setts, dark green launch with a tanned sail, workboat with a boom, steam ferry with an ochre
funnel, punt with a cloth canopy, yellow and cream market awning, green iron with glass.

Staging only. All of it is scenery: nothing rolls, floats, steers or carries passengers. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## How the pieces fit
* **Vehicles** point to +X (Unreal +X). Land vehicles stand on z = 0. **Boats** have z = 0 on the waterline.
* **Street track** `0913` to `0915`, `1413` to `1415`: z = 0 is the street surface *and* the rail head, the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Gauge 0.76 m.
  Curves and points use the same 12 m radius and 22.5 degrees as the ballast track `0413` to `0415`, so both can be planned on one grid. Double track: 2.60 m between the centres.
* **Tram and wagons** are built for a rail head at 0.28 m, like the carriage `0418`. **On the street track place them 0.28 m lower** (z = -0.28).
* **Tram stop** `0912`: middle of the island 2.00 m beside the track centre line, track on its -Y side, `RampEnd` at both ends (the second turned by 180 degrees). The entrance step of the tram is then 13 cm away and 13 cm higher.
* **Cargo platform** `1412`: middle 3.00 m beside the track centre line, `CartRamp` at the end.
* **Shelters** `0916`, `0920`, `1420` open to -Y (Unreal +Y). The canopy `1416` runs along X; a tram fits beside it, not under it.

## Sizes
| Row | Compact (V2) | Larger (V3) |
|---|---|---|
| 01 Handcart | upright hand truck | dray for four people, 4.7 m |
| 02 Freight wagon | pull wagon with red wheels | wagon with canvas tilt |
| 03 Wheelbarrow | slab barrow with plank wheel | two-wheeled hay barrow |
| 04 Market cart | tray cart with striped shade | stall wagon with counter and awning |
| 05 Ferry | launch for about ten | steam ferry with two decks, 22 m |
| 06 Fishing boat | flat-bottomed dory | workboat with a boom, 10.6 m |
| 07 River boat | punt with cloth canopy | covered cargo barge, 15.4 m |
| 08 Rowing boat | tender with two transoms | gig for six rowers |
| 09 Oars | wall rack with paddles | trestle with ten sweeps |
| 10 Rudder | lift-out rudder with yoke | ship's rudder on baulks |
| 11 Pallet | half pallet with rope grips | crane tray with four chains |
| 12 Platform | tram island, 0.25 m | cargo platform, 1.00 m |
| 13 to 15 Track | single street track, curve, point | double track, curve, crossover |
| 16 Waiting pavilion | glazed tram shelter | canopy on three columns, 11 m |
| 17 Timetable board | stop pole with a tram sign | two-sided line board, 4.9 m |
| 18 Rail vehicle | tip wagon with stone | street tram, 8.5 m |
| 19 Luggage | porter's barrow | long platform trolley |
| 20 Trail shelter | round dry-stone niche | hut with veranda, bunks and stove |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0901_HandTruck_ToePlate | primary | 0.54 x 0.59 x 1.32 | one-off | 7,712 | 5 | on the ground under the toe plate, middle; the load stands on +X |
| ORRA-0902_PullWagon_RedWheels | primary | 1.59 x 0.8 x 0.74 | one-off | 14,980 | 4 | on the ground under the middle of the bed; the handle points to +X |
| ORRA-0903_SlabBarrow_PlankWheel | primary | 1.81 x 0.59 x 0.64 | one-off | 7,112 | 5 | on the ground under the middle of the bed; the wheel is on +X |
| ORRA-0904_TrayCart_StripedShade | primary | 1.43 x 0.89 x 2.14 | one-off | 22,532 | 7 | on the ground under the middle of the cart; customers stand on -Y, handles on +X |
| ORRA-0911_HalfPallet_RopeGrips | primary | 0.95 x 0.6 x 0.58 | one-off | 15,140 | 3 | centre of the underside |
| ORRA-0919_PortersBarrow_TwoWheel | primary | 2.1 x 0.83 x 0.8 | one-off | 12,996 | 8 | on the ground under the middle of the bed; handles on +X |
| ORRA-1401_LongDray_FourPerson | primary | 4.7 x 1.69 x 1.44 | one-off | 40,012 | 11 | on the ground under the axle; handles at both ends of X |
| ORRA-1402_TiltWagon_CanvasHoops | primary | 5.51 x 2.35 x 2.46 | one-off | 58,600 | 9 | on the ground under the middle of the bed; the pole points to +X |
| ORRA-1403_HayBarrow_StaveRacks | primary | 2.3 x 1.48 x 1.45 | one-off | 24,360 | 7 | on the ground under the axle; the handles point to +X |
| ORRA-1404_StallWagon_CounterAwning | primary | 4.4 x 2.21 x 2.7 | one-off | 109,060 | 14 | on the ground under the middle of the wagon; customers stand on -Y, the pole points to +X |
| ORRA-1411_CraneTray_FourChains | primary | 1.83 x 1.31 x 2.18 | one-off | 53,672 | 3 | centre of the underside |
| ORRA-1419_PlatformTrolley_Long | primary | 3.38 x 1.1 x 1.37 | one-off | 29,268 | 9 | on the ground under the middle; the pull bar is on +X |
| ORRA-0905_FerryLaunch_GreenHull | primary | 9.6 x 3.19 x 6.8 | one-off | 76,426 | 22 | on the waterline amidships; the bow points to +X |
| ORRA-0906_Dory_FlatBottom | primary | 4.36 x 1.42 x 0.88 | one-off | 22,676 | 12 | on the waterline amidships; the bow points to +X |
| ORRA-0907_CanopyPunt_CrateLoad | primary | 6.23 x 1.61 x 2.23 | one-off | 70,338 | 17 | on the waterline amidships; the bow points to +X |
| ORRA-0908_PramTender_TwoTransoms | primary | 2.66 x 1.3 x 0.72 | one-off | 17,892 | 9 | on the waterline amidships; the bow points to +X |
| ORRA-0909_PaddleRack_WallMounted | primary | 1.04 x 0.14 x 1.57 | one-off | 7,548 | 1 | on the floor at the wall, middle; the rack hangs on the wall behind y = 0 |
| ORRA-0910_YokeRudder_LiftOut | primary | 0.55 x 0.52 x 0.83 | one-off | 4,272 | 2 | on the hinge line at the waterline, middle of the boat; the blade points to -X (aft) |
| ORRA-1405_SteamFerry_TwoDecks | primary | 23.38 x 5.8 x 9.4 | one-off | 181,800 | 18 | on the waterline amidships; the bow points to +X |
| ORRA-1406_Workboat_LoadingBoom | primary | 11.88 x 3.86 x 7.7 | one-off | 90,476 | 15 | on the waterline amidships; the bow points to +X |
| ORRA-1407_CargoBarge_HoopedCover | primary | 16.71 x 3.93 x 3.2 | one-off | 117,736 | 26 | on the waterline amidships; the bow points to +X |
| ORRA-1408_PullingGig_SixOars | primary | 8.77 x 1.66 x 1.19 | one-off | 50,008 | 18 | on the waterline amidships; the bow points to +X |
| ORRA-1409_SweepTrestle_TenOars | primary | 4.55 x 1.17 x 1.44 | one-off | 20,736 | 5 | on the ground in the middle, oars along X |
| ORRA-1410_ShipRudder_OnBaulks | primary | 4.16 x 2 x 0.5 | one-off | 12,036 | 5 | on the ground under the middle; the rudder lies along X, head at +X |
| ORRA-0913_StreetTrack_InSetts | primary | 4 x 2 x 0.17 | one-off | 21,560 | 1 | start of the piece on the centre line, on the street surface; the track runs along +X |
| ORRA-0914_StreetTrack_Curve12m | primary | 4.97 x 2.84 x 0.17 | one-off | 25,464 | 5 | start of the piece on the centre line, on the street surface; it leaves along +X and turns to +Y (Unreal: -Y) |
| ORRA-0915_StreetPoint_OneTongue | primary | 6.01 x 3.32 x 0.17 | one-off | 57,108 | 4 | start of the piece on the centre line, on the street surface; the main track runs along +X, the branch leaves to +Y (Unreal: -Y) |
| ORRA-1413_StreetTrack_Double | primary | 4 x 4.6 x 0.17 | one-off | 50,192 | 1 | start of the piece on the centre line of the first track, on the street surface; the second track lies at y = +2.60 m (Unreal: -2.60 m) |
| ORRA-1414_StreetTrack_DoubleCurve | primary | 5.97 x 5.44 x 0.17 | one-off | 72,660 | 6 | start of the piece on the centre line of the outer track, on the street surface; it turns to +Y (Unreal: -Y) |
| ORRA-1415_StreetCrossover_TwoLevers | primary | 12 x 4.6 x 1.2 | one-off | 199,744 | 3 | start of the piece on the centre line of the first track, on the street surface; the second track lies at y = +2.60 m (Unreal: -2.60 m) |
| ORRA-0918_TipWagon_StoneLoad | primary | 2.08 x 1.36 x 1.16 | one-off | 25,436 | 2 | on the ground under the middle, wheels on the rail head at z = 0.28 m; the length runs along X |
| ORRA-1418_StreetTram_GreenCream | primary | 8.53 x 2.16 x 4.95 | one-off | 105,796 | 4 | on the ground under the middle, wheels on the rail head at z = 0.28 m; the length runs along X. On the street track ORRA-0913 to 0915 and 1413 to 1415 the rail head is the street surface: place the tram 0.28 m lower |
| ORRA-0912_TramStopIsland | primary | 4 x 1.6 x 1.35 | one-off | 8,856 | 2 | on the street surface in the middle of the module; the track side is -Y (Unreal: +Y) |
| ORRA-0912_TramStopIsland_RampEnd | companion | 2.4 x 1.6 x 1.38 | one-off | 12,128 | 3 | on the street surface at the end of the island, middle; the ramp goes down along +X |
| ORRA-1412_CargoPlatform | primary | 6 x 4.17 x 1.42 | one-off | 43,536 | 3 | on the ground in the middle of the module; the track side is -Y (Unreal: +Y) |
| ORRA-1412_CargoPlatform_CartRamp | companion | 7.13 x 4.45 x 1.17 | one-off | 61,158 | 5 | on the ground at the end of the platform, middle; the ramp goes down along +X |
| ORRA-0916_TramShelter_GlassRoof | primary | 3.36 x 1.85 x 2.8 | one-off | 30,336 | 7 | centre of the shelter on the ground; the open side faces -Y (Unreal: +Y) |
| ORRA-1416_StationCanopy_Butterfly | primary | 11.04 x 5.06 x 3.9 | one-off | 95,148 | 7 | centre of the canopy on the ground; the length runs along X |
| ORRA-0917_TramStopPole | primary | 0.43 x 0.93 x 3.36 | one-off | 7,972 | 3 | on the ground under the post; the sign arm points to -Y (Unreal: +Y) and its faces look along X |
| ORRA-1417_LineBoard_TwoSided | primary | 5.26 x 1.08 x 3.06 | one-off | 66,680 | 3 | centre of the foot on the ground; the two faces look to -Y and +Y |
| ORRA-0920_RainNiche_DryStone | primary | 2.35 x 2.58 x 2.94 | one-off | 64,670 | 10 | centre of the round wall on the ground; the door side faces -Y (Unreal: +Y) |
| ORRA-1420_TrailHut_Veranda | primary | 6.22 x 5.57 x 3.92 | one-off | 130,518 | 23 | centre of the hut on the ground; the veranda faces -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-0901_HandTruck_ToePlate**: One-person hand truck for sacks and crates, 1.32 m high, 0.55 m wide, standing upright on its toe plate and two iron wheels. Carries one crate or two sacks (ORRA-0382, 0911).
* **ORRA-0902_PullWagon_RedWheels**: Small four-wheeled wagon that one person pulls along a lane or a quay, bed 1.08 x 0.57 m, 0.60 m high at the sides, painted boards with iron straps, red cast wheels, turning front axle and a folding pull bar. A sack and an empty slatted crate are part of the mesh.
* **ORRA-0903_SlabBarrow_PlankWheel**: Narrow stone barrow for terraces and garden paths, 1.85 m long, 0.60 m wide: plank wheel with an iron tyre, low flat bed, raked head board, loaded with five field stones that are part of the mesh.
* **ORRA-0904_TrayCart_StripedShade**: Tray cart for one seller in a narrow lane, 0.95 x 0.55 m without the handles, 2.2 m high with its striped shade. Two stepped trays with fruit, bread and wax candles, a shelf with a crate and a copper can below. Goods are part of the mesh.
* **ORRA-0911_HalfPallet_RopeGrips**: Half pallet, 0.80 x 0.60 m, that two people lift by its rope handles, with a small cask and a crate. Two of them cover one full pallet ORRA-0411.
* **ORRA-0919_PortersBarrow_TwoWheel**: Porter's barrow for one person, 2.05 m long, 0.72 m wide, two red cast wheels, slatted bed with an iron nose rack, loaded with three travelling cases and a rope. Cases are part of the mesh.
* **ORRA-1401_LongDray_FourPerson**: Long two-wheeled dray for four people, 4.7 m over the handles, flat bed 3.1 x 1.1 m at 0.86 m, wheels 1.20 m. It is pushed and pulled from both ends and stands level on four legs. The four stakes with chains keep casks and timber from rolling off. Wheels are fixed.
* **ORRA-1402_TiltWagon_CanvasHoops**: Freight wagon with a canvas tilt on six hoops, bed 3.5 x 1.7 m, 2.45 m high, front wheels 0.84 m on a turntable, rear wheels 1.16 m, pull bar with a cross handle and a ring for a second team. Crates and sacks stand inside. Open at both ends of the tilt. What pulls it is not in the brief, so there is no harness.
* **ORRA-1403_HayBarrow_StaveRacks**: Two-wheeled farm barrow for two people, 2.3 m long, 1.35 m wide, with flared stave racks, heaped with hay; a fork sticks in the load. Load and fork are part of the mesh.
* **ORRA-1404_StallWagon_CounterAwning**: Market wagon with a counter 3.1 m long, for two or three sellers: panelled body on springs, drop leaf, two shelves, yellow and cream awning after the market picture, hanging brass scale, lantern. 2.75 m high, awning edge at 2.2 m. It stands on four props. Goods are part of the mesh.
* **ORRA-1411_CraneTray_FourChains**: Loading tray for the quay crane, 1.8 x 1.3 m, planks in a green angle-iron frame, four chains to one ring 2.13 m up, with casks, sacks and a crate. Hang the ring on the hook of the crane ORRA-0593 or 1093; standing on the ground the chains would normally lie slack, so use it hanging.
* **ORRA-1419_PlatformTrolley_Long**: Long platform trolley for the luggage of a whole carriage, bed 2.8 x 1.04 m at 0.62 m, green tube rails at both ends, sprung wheels, folding pull bar. Six cases, a canvas roll and a hat box are part of the mesh.
* **ORRA-0905_FerryLaunch_GreenHull**: Small ferry launch for about ten people after the harbour pictures: 8.6 x 2.8 m, dark green carvel hull with a bone-white band, varnished cabin with leaning windows and open doorway at the back, mast with a tanned sail furled on the boom, green davit, rope fenders. 6 m high above the water, draught 0.62 m. The cabin has benches, blanket, wheel and lamp, but its collision is one closed block. Water inside the hull is hidden by the deck.
* **ORRA-0906_Dory_FlatBottom**: Flat-bottomed dory for one fisher, 3.7 x 1.4 m, straight flared sides of four strakes, cross-planked bottom, narrow stern. Oars with slate-blue tips, two withy pots and a bailer are part of the mesh. It can be dragged up a beach: the bottom is flat at z = -0.13 m. Water inside the hull must be masked in Unreal.
* **ORRA-0907_CanopyPunt_CrateLoad**: River punt for one, after the bridge picture: 5.9 x 1.4 m, flat bottom, blunt ends to stand on, a cloth canopy on six thin poles and a load of cabbages and roots in slatted crates. The pole lies along the right side. Draught 0.15 m. Load is part of the mesh. Water inside the hull must be masked in Unreal.
* **ORRA-0908_PramTender_TwoTransoms**: Tender for one or two people, 2.45 x 1.26 m, varnished lapped planking with transoms at both ends, so it is short enough to be hoisted on a larger boat. Two short oars, copper bailer, painter. Water inside the hull must be masked in Unreal.
* **ORRA-0909_PaddleRack_WallMounted**: Wall rack with three single paddles, 1.42 and 1.50 m long, blade tips in three colours, and a boat hook. For small craft without rowlocks. Needs a wall behind it; the boards touch y = 0.
* **ORRA-0910_YokeRudder_LiftOut**: Small lift-out rudder for a rowing boat, 0.82 m high, varnished, with brass pintles and a yoke with two steering lines instead of a tiller. Hang it on the stern; for a wall or a bench the lines would lie differently.
* **ORRA-1405_SteamFerry_TwoDecks**: Steam ferry with two decks after the harbour pictures: 22 x 5.2 m, black hull with a red bottom, white deck house, ochre funnel with a black top, varnished wheelhouse, benches under a sun sail on the upper deck, 8.1 m to the mast top, draught 1.15 m. The main deck lies 0.85 m above the water, the gate threshold at 1.20 m, the upper deck at 3.12 m. The deck house and wheelhouse are closed: exterior model. No smoke: add it at the funnel mouth in Unreal, x 0.75, z 5.9 m. Decks carry collision and can be walked on; bulwarks and rails have none.
* **ORRA-1406_Workboat_LoadingBoom**: Coastal workboat after the harbour picture: 10.6 x 3.35 m, white hull with a slate-blue top strake and red bottom, wheelhouse aft, mast with a loading boom over the hatch, hand windlass, casks, fish boxes and a net heap. 6.6 m high above the water, draught 0.95 m. Deck 0.50 m above the water, walkable. Wheelhouse is closed. Gear is part of the mesh.
* **ORRA-1407_CargoBarge_HoopedCover**: Covered cargo barge for river and harbour, 15.4 x 3.5 m, flat bottom, blunt ends: hold with a waxed cover on seven hoops, open at the front end where sacks and casks stand, small green cabin at the stern with a stove pipe, long tiller, windlass, gang plank on the side deck. 2.6 m high above the water, draught 0.55 m. Decks lie 0.62 m above the water and are walkable. How it is moved is not in the brief: there are bitts for a tow and a pole on the roof, no engine. The front part of the hold is open to below the waterline: mask the water there in Unreal.
* **ORRA-1408_PullingGig_SixOars**: Pulling gig for six rowers and a helm, 8.2 x 1.6 m: long, narrow, lapped planking in dark green and white. Six thwarts with foot stretchers, thole pins on alternating sides, six 4.1 m oars laid inside, rudder with a yoke and lines. Water inside the hull must be masked in Unreal.
* **ORRA-1409_SweepTrestle_TenOars**: Trestle rack of a boat crew with ten sweeps of 4.3 to 4.45 m on two levels, blades with painted tips, leather collars, and a coil of rope. 1.42 m high, 4.6 m long, for a boat shed or a slipway.
* **ORRA-1410_ShipRudder_OnBaulks**: Rudder of a cargo ship taken off for repair, 3.7 m long, 1.2 m wide, 21 cm thick, four planks with iron straps and pintles, copper sheathing at the foot, lying on three baulks with wedges, a tar pot and a rope. Yard dressing for the slipway ORRA-0089, 0589 or 1089.
* **ORRA-0913_StreetTrack_InSetts**: Straight street track, 4 x 2 m: two grooved rails flush in dark setts, pale edge stones to the paving. z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower.
* **ORRA-0914_StreetTrack_Curve12m**: Curved street track, centre-line radius 12 m, 22.5 degrees, end point x 4.592, y 0.913 m: the same geometry as the ballast track ORRA-0414, so both sets can be planned on one grid. z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower.
* **ORRA-0915_StreetPoint_OneTongue**: Street point: main track 6 m, branch on a 12 m radius to 22.5 degrees plus 1.35 m straight, branch end x 5.839, y 1.430 m, the same as the ballast switch ORRA-0415. One moving tongue, iron cover plates, a flush box for the setting iron. The tongue does not move; it is a visual piece. z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower.
* **ORRA-1413_StreetTrack_Double**: Double street track, 4 x 4.6 m, track centres 2.60 m apart, enough for two trams 2.0 m wide to pass with 0.6 m between them. z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower.
* **ORRA-1414_StreetTrack_DoubleCurve**: Curve of the double street track, 22.5 degrees: outer track on a radius of 14.60 m, inner track on 12 m. End of the outer track x 5.587, y 1.111 m; of the inner track x 4.592, y 3.513 m. z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower.
* **ORRA-1415_StreetCrossover_TwoLevers**: Crossover between the two tracks of the double street line, 12 x 4.6 m, so a tram can change to the other track at the end of the line: two points, two crossings, two levers with red weights. It replaces three pieces of ORRA-1413. The levers stand between the tracks, 1.30 m from each centre line; the tram ORRA-1418 passes them with 13 cm to spare at its steps. z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower.
* **ORRA-0918_TipWagon_StoneLoad**: Small tip wagon for stone and gravel, 2.08 m over the buffers, 1.36 m wide, 1.45 m high with its load: riveted green trough on rockers, two latches. The trough does not tip. Its buffers stand 0.585 m high, 0.215 m lower than on the carriage ORRA-0418, so couple these wagons with each other. Load is part of the mesh.
* **ORRA-1418_StreetTram_GreenCream**: Street tram after the street picture: 8.5 x 1.96 m, dark green below with thin ochre lining, cream window posts, tarred roof with a raised row of lights, open platforms at both ends, brass headlamps, collector pole. 3.3 m high above the ground datum without the pole; the pole wheel meets the overhead wire 4.87 m above the rail head. Floor 0.62 m above the rail, entrance step 0.37 m. The saloon has benches, poles and lamps and can be seen through the glass, but the collision is one closed body. Route boards carry a colour, no writing.
* **ORRA-0912_TramStopIsland**: Low tram stop for the middle of a street, 4 x 1.6 m, 0.25 m high: stone kerbs, dark warning strip, paving and an iron guard rail on the road side. For the street track ORRA-0913: centre line at y = -2.00 m, so the entrance step of the tram ORRA-1418 is 13 cm away and 13 cm higher. Pieces join end to end and the rails run through. The two open ends show rough fill: close them with the ramp piece.
* **ORRA-0912_TramStopIsland_RampEnd**: Ramp for the end of the tram island ORRA-0912, 2.4 m long, slope 1 : 9.6, between two green bollards with white bands, 1.15 m apart. For the other end turn it by 180 degrees.
* **ORRA-1412_CargoPlatform**: Cargo platform module, 6 x 4 m, 1.00 m high, for carts, casks and the crane: heavy stone faces, fender posts and an iron-edged timber on the track side, sett paving, two bollards at the back edge, iron rungs. Track centre line at y = -3.00 m, so 1.00 m from the edge. The floor of the carriage ORRA-0418 lies 10 cm lower. The two open ends show rough fill: close them with the ramp piece or continue with the next module.
* **ORRA-1412_CargoPlatform_CartRamp**: Ramp for carts to the cargo platform ORRA-1412, 7 m long, 4 m wide, slope 1 : 7 (8.1 degrees), 3.36 m between the kerbs, with a raised row of setts every 80 cm so that wheels and feet hold, and two guard stones.
* **ORRA-0916_TramShelter_GlassRoof**: Small tram shelter for six people, 3.3 x 1.6 m, 2.8 m high: green cast posts, glazed back and half sides, curved glass roof with a cream hanging edge, bench, globe lamp, copper gutter. The round sign shows a tram, no writing. Stands on the street, the island ORRA-0912 or any pavement. Rain and wet glass are up to the material in Unreal.
* **ORRA-1416_StationCanopy_Butterfly**: Station canopy for a wide platform or a tram terminus, 11 x 5 m, open all round: three cast columns, riveted ribs that rise from a middle gutter to both edges, glass over the outer part, varnished boards inside, cream hanging edge, two double benches for sixteen people, four globe lamps. Lowest edge 3.65 m, so a tram (3.3 m without its pole) can stand beside it, but not under it. Rainwater runs down inside the columns.
* **ORRA-0917_TramStopPole**: Stop sign for one tram line: fluted green post 3.36 m high on a stone foot, round enamel sign with a tram, lantern, a small round seat and a framed card with seven dots for the stops, one of them red. No writing anywhere. The post must stand at least 1.15 m from the track centre: the arm belongs on the pavement side or along the track.
* **ORRA-1417_LineBoard_TwoSided**: Information board for a terminus, 4.9 m wide, 3.05 m high, the same on both faces: a line map with a coast and three coloured lines, nine rows of turning slats with a colour mark each, and a notice field with picture sheets, under a curved glass hood with two lanterns. No writing. The map is a decoration: its coast and lines do not show the real layout of Bellmouth. Replace the first field if you want a true map.
* **ORRA-0920_RainNiche_DryStone**: Round shelter for one or two walkers, laid dry from field stone without mortar: 2.35 m across, 2.9 m high with its marker stone. The wall closes above in ever smaller rings under a cover slab. Door opening 0.74 x 1.78 m, so a tall character must bend or stay in front. Inside: a half-round stone seat with a wooden board, floor flags, a hook with a lantern. The tile on the right shows the wave sign of the coast path.
* **ORRA-1420_TrailHut_Veranda**: Hut for walkers on the coast path, 5.1 x 3.0 m with a 1.5 m veranda under the same roof: stone foot, plank walls, cream windows, green louvred shutters, shake roof 3.9 m high, iron stove with its pipe through the roof. It can be entered: floor and veranda 16.5 cm above the ground, door opening 0.94 x 2.0 m with the leaf open inside. Inside: two bunks with mattresses and rolled blankets, table, bench, jug and cups. Outside: bench, split logs, a cask that takes the rain from the gutter, a lantern and the house sign of the trail tiles.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AwningStriped | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullBlack | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TrackBallast | 1.0 | 2048 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 25 passed clean, 17 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0901_HandTruck_ToePlate: texel_density: M_BM_RopeFibre: 2.41x the density its 0.125 m tile implies
* ORRA-0902_PullWagon_RedWheels: texel_density: M_BM_RopeFibre: 4.95x the density its 0.125 m tile implies
* ORRA-0904_TrayCart_StripedShade: uv_area: 160 of 22532 triangles (0.71%) have no UV area
* ORRA-0919_PortersBarrow_TwoWheel: texel_density: M_BM_RopeFibre: 2.58x the density its 0.125 m tile implies
* ORRA-1401_LongDray_FourPerson: uv_area: 224 of 40012 triangles (0.56%) have no UV area
* ORRA-1402_TiltWagon_CanvasHoops: uv_area: 434 of 58600 triangles (0.74%) have no UV area
* ORRA-1402_TiltWagon_CanvasHoops: texel_density: M_BM_RopeFibre: 2.29x the density its 0.125 m tile implies
* ORRA-1403_HayBarrow_StaveRacks: uv_area: 340 of 24360 triangles (1.40%) have no UV area
* ORRA-1411_CraneTray_FourChains: texel_density: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies
* ORRA-1419_PlatformTrolley_Long: texel_density: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies
* ORRA-0906_Dory_FlatBottom: texel_density: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies
* ORRA-0907_CanopyPunt_CrateLoad: texel_density: M_BM_RopeFibre: 2.57x the density its 0.125 m tile implies
* ORRA-0908_PramTender_TwoTransoms: texel_density: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies
* ORRA-0909_PaddleRack_WallMounted: pivot: origin is 0.240 m outside the bounds
* ORRA-0910_YokeRudder_LiftOut: texel_density: M_BM_RopeFibre: 3.07x the density its 0.125 m tile implies
* ORRA-1408_PullingGig_SixOars: texel_density: M_BM_RopeFibre: 2.1x the density its 0.125 m tile implies
* ORRA-0918_TipWagon_StoneLoad: pivot: origin is 0.257 m outside the bounds
* ORRA-1418_StreetTram_GreenCream: pivot: origin is 0.257 m outside the bounds
* ORRA-1418_StreetTram_GreenCream: texel_density: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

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
