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
