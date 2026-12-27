# Batch_065 - Vehicles and travel: waiting and serving, wet coast, old and repaired

60 catalog rows, each with its own construction, and 7 companion pieces (67 meshes):

* **ORRA-1901 to 1920**, V4 "stationary service or waiting configuration": the thing stands, serves or waits. The handcart is a market stand on folded legs, the ferry lies at its landing on a guide rope, the van stands at the platform with its doors folded back.
* **ORRA-2401 to 2420**, V5 "wet-weather coastal finish": built for rain and salt. Hoods, sheets, gutters, copper edges, tarred wood, open joints and drains; the storm ferry has a curved foredeck and flaps that let water off the deck.
* **ORRA-2901 to 2920**, V6 "older repaired working configuration": old, mended many times, still at work. Scarfed timbers, odd wheels, new strakes, bolted rails; new pale wood shows where something was replaced.

None of these 60 rows was counted as finished in the tracker before this batch, so all 60 are `role: "primary"`. V1 of the same twenty subjects is in Batch_015, V2 and V3 in Batch_024.

Staging only. All of it is scenery: nothing rolls, floats, steers or carries passengers. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Heights and directions

* **Vehicles point to +X.** Land vehicles stand on z = 0. **Boats have z = 0 on the waterline**, except those laid up ashore (1906, 2408, 2906) or hung up (1910, 2410, 2910): there z = 0 is the ground.
* **Track** runs along +X from the origin, z = 0 is the ground under the ballast, the **rail head is at 0.28 m**, gauge 0.76 m, curve radius 12 m and 22.5 degrees: the same as ORRA-0413 to 0415. It does not join the street track of Batch_024 without a 0.28 m step.
* **Platforms** 1912, 2412, 2912 are 4 x 3 m modules, 0.80 m high, track edge on -Y, like ORRA-0412. The track centre line lies 2.50 m in front of the middle of the platform (y = -2.50).
* **Rail vehicles** 1918, 2418, 2918: rail head 0.28 m, floor 0.90 m, buffers 0.80 m; put the next one 4.33 m further along X, like ORRA-0418.
* **Pavilions and timetables** stand on a platform (z = 0.80 m); their fronts look to -Y (Unreal: +Y).
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.

## Joints

| Pieces | Go on with |
|---|---|
| 1914, 2414, 2914 (curves), 2413, 2913 (straights), both ends | each other and ORRA-0413, 0414, 0415 |
| 1915, 2415, 2915 (switches), start, main end, branch end | the same |
| 1913 (end stop) | only its start joins other track; turn it by 180 degrees for the other end of a line |
| 1912, 2412, 2912 (platforms), both ends | each other and ORRA-0412 |
| 1918, 2418, 2918 (rail vehicles) | each other and ORRA-0418, 4.33 m apart |
| `1905 ..._Rope6m` | each other, the points `rope_a` and `rope_b` of the ferry, `rope` of the shore post |

The switches cannot be thrown, they are one mesh each: 1915 is set for the branch, 2415 and 2915 for the main track.

## Loose parts

| Part | Goes on the point | Turn |
|---|---|---|
| `1905 PassengerFerry_RopeHauled_Ramp` (use it twice) | `hinge_a`, and turned by 180 degrees on `hinge_b` | about Y: +6 degrees on a landing 0.40 m above the water, 0 level, -65 raised |
| `1905 ..._ShorePost` | on the landing, 0.40 m above the water, in line with the rope | none |
| `1907 Riverboat_BoardingPlank` | `boarding` on the bow deck of 1907, `boat` end first | about Y, down to the quay |
| `1908 HarborRowboat_Ready` | point `boat` of `1908 HarborRowboat_Davits`, or on the water | none |
| `1918 RailCarriage_LoadingPlate` | on the carriage floor at y = -0.60 m, over the platform edge | none |
| `2405 PassengerFerry_StormDoor` | `cabin door` | about Z: -90 degrees shut, -180 degrees open |

## What is different

| Subject | V4, waiting or serving | V5, wet coast | V6, old and repaired |
|---|---|---|---|
| 01 Handcart | 1901: market stand on folded legs, tent roof | 2401: tarred box with two sloping lids | 2901: spindle sides, one odd wheel, new shaft arm |
| 02 Freight wagon | 1902: low bed between the wheels, tail ramp down | 2402: solid broad wheels, load under a sheet | 2902: ladder sides, scarfed drawbar, spare wheel |
| 03 Wheelbarrow | 1903: oval willow tub | 2403: riveted iron pan on a pipe frame | 2903: one leg of wood, one of iron, green board |
| 04 Market cart | 1904: copper urn and parasol | 2404: brass-framed glass case, gutter, curtain | 2904: forked branch for a leg, oar for a post |
| 05 Passenger ferry | 1905: flat, hauled along a rope | 2405: long glazed cabin, curved foredeck | 2905: lugsail with patches, splinted mast |
| 06 Fishing skiff | 1906: under a cover on trestles | 2406: lapped planks, hood on five hoops | 2906: on rollers and lashed poles, frames doubled |
| 07 Covered riverboat | 1907: glazed roof lantern, laid table | 2407: boarded barrel roof, roll-down curtains | 2907: tunnel of sewn cloth on bent hoops |
| 08 Harbor rowboat | 1908: varnished, on davits | 2408: keel up on two baulks | 2908: new strakes, copper patches, odd oars |
| 09 Oar set | 1909: eight oars in a ring stand | 2409: rack under its own roof | 2909: bench where an oar is being scarfed |
| 10 Rudder | 1910: hung from a three-legged frame | 2410: copper-covered drop blade | 2910: strapped blade in a repair frame |
| 11 Cargo pallet | 1911: collars and jars, lid off | 2411: raised feet, sheeted crates | 2911: five mended pallets, a sixth as spare wood |
| 12 Platform | 1912: stair in the back, lamp, scale | 2412: weather wall, drain, ribbed edge | 2912: broken middle bridged with timber |
| 13 Straight track | 1913: end stop weighted with stones | 2413: stone drain across | 2913: three short rails, new sleepers |
| 14 Curved track | 1914: boarded foot crossing | 2414: check rail and gutter | 2914: shored with stakes and props |
| 15 Rail switch | 1915: locked for the branch, signal | 2415: lever in a small housing | 2915: older kind without blades |
| 16 Pavilion | 1916: half kiosk, half bench | 2416: iron and glass, rain chains | 2916: against an old wall, propped |
| 17 Timetable board | 1917: four roller blinds behind glass | 2417: glazed pillar under a copper hood | 2917: made from a blue door |
| 18 Rail carriage | 1918: louvred fruit van, doors open | 2418: low wagon under a tarred sheet | 2918: slatted van, one wagon wheel |
| 19 Luggage trolley | 1919: brass hoops, carpet | 2419: folding hood | 2919: four wheels of four kinds |
| 20 Trail shelter | 1920: cone roof on one mast | 2420: four walls in a cross | 2920: an old boat as the roof |

No writing anywhere: the timetables carry pictures, coloured discs and rows of dots only. The pieces do not say what drives the boats, because the catalog does not say it either: 1905 is hauled by hand, 2905 sails, 2405 leaves it open.
