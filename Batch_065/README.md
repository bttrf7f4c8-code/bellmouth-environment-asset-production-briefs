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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1901_Handcart_MarketStand | primary | 2.66 x 1.5 x 2.34 | one-off | 58,728 | 13 | on the ground under the axle; the handles point to +X, the counter side is -Y (Unreal: +Y) |
| ORRA-1902_FreightWagon_LowBed_RampDown | primary | 6.62 x 1.9 x 1.34 | one-off | 69,096 | 15 | on the ground in the middle of the wagon bed; the drawbar points to +X, the ramp to -X |
| ORRA-1903_Wheelbarrow_WickerTub | primary | 1.91 x 0.67 x 0.98 | one-off | 32,962 | 5 | on the ground under the middle of the tub; the wheel points to +X |
| ORRA-1904_PushCart_CopperUrn | primary | 2.72 x 2.38 x 2.56 | one-off | 32,034 | 8 | on the ground in the middle of the cart; people are served on the -Y side (Unreal: +Y), the handle points to -X |
| ORRA-1909_OarSet_RingStand | primary | 1 x 0.91 x 2.83 | one-off | 16,800 | 4 | centre of the stand on the ground |
| ORRA-1910_Rudder_OnSheerLegs | primary | 2.21 x 2.14 x 3.23 | one-off | 9,500 | 5 | on the ground under the middle of the three legs |
| ORRA-1905_PassengerFerry_RopeHauled | primary | 9.2 x 4.25 x 3.47 | one-off | 83,572 | 13 | on the waterline amidships; the ferry goes along +X and -X, the guide rope lies on the -Y side |
| ORRA-1905_PassengerFerry_RopeHauled_Ramp | companion | 1.95 x 2.7 x 0.15 | one-off | 10,292 | 1 | middle of the hinge line; the leaf points to +X. Turn it about Y |
| ORRA-1905_PassengerFerry_RopeHauled_Rope6m | companion | 6 x 0.03 x 0.08 | 6 x 0 x 0 | 574 | 0 | start of the rope |
| ORRA-1905_PassengerFerry_RopeHauled_ShorePost | companion | 1.95 x 1.09 x 1.23 | one-off | 11,072 | 3 | on the ground between the sills; the rope leaves towards +X |
| ORRA-1906_FishingSkiff_OnTrestles | primary | 5.94 x 2.38 x 1.89 | one-off | 52,912 | 9 | on the ground under the middle of the boat; the bow points to +X |
| ORRA-1907_Riverboat_LanternRoof | primary | 10.26 x 2.64 x 4.01 | one-off | 88,416 | 41 | on the waterline amidships; the bow points to +X |
| ORRA-1907_Riverboat_BoardingPlank | companion | 2.6 x 0.85 x 1.05 | one-off | 5,144 | 2 | middle of the upper end where it rests on the boat; it points to +X. Tilt it about Y to reach the quay |
| ORRA-1908_HarborRowboat_Ready | primary | 4.01 x 1.46 x 1.04 | one-off | 30,716 | 15 | on the waterline amidships; the bow points to +X |
| ORRA-1908_HarborRowboat_Davits | companion | 3.1 x 1.28 x 2.48 | one-off | 13,480 | 6 | on the quay between the two davits, 0.55 m in front of their feet; the water side is -Y (Unreal: +Y) |
| ORRA-1913_RailStraight_EndStop | primary | 4.03 x 2.3 x 1.97 | one-off | 36,032 | 6 | start of the piece on the centre line, on the ground; the track runs along +X |
| ORRA-1914_RailCurve_FootCrossing | primary | 5.03 x 4.32 x 1.12 | one-off | 37,622 | 17 | start of the piece on the centre line, on the ground; it leaves along +X and turns to +Y (Unreal: -Y) |
| ORRA-1915_RailSwitch_BranchLamp | primary | 6.03 x 4.58 x 1.99 | one-off | 60,678 | 9 | start of the piece on the centre line, on the ground; the main track runs along +X, the branch leaves to +Y (Unreal: -Y) |
| ORRA-2413_RailStraight_CrossDrain | primary | 4 x 3.18 x 0.42 | one-off | 30,528 | 5 | start of the piece on the centre line, on the ground; the track runs along +X |
| ORRA-2414_RailCurve_CheckRailGutter | primary | 5.16 x 3.65 x 0.4 | one-off | 32,916 | 9 | start of the piece on the centre line, on the ground; it leaves along +X and turns to +Y (Unreal: -Y) |
| ORRA-2415_RailSwitch_HoodedLever | primary | 6.06 x 4.35 x 1.43 | one-off | 60,302 | 8 | start of the piece on the centre line, on the ground; the main track runs along +X, the branch leaves to +Y (Unreal: -Y) |
| ORRA-2913_RailStraight_ShortRails | primary | 4 x 2.65 x 0.29 | one-off | 28,628 | 4 | start of the piece on the centre line, on the ground; the track runs along +X |
| ORRA-2914_RailCurve_ShoredRail | primary | 5.03 x 3.13 x 0.47 | one-off | 33,667 | 9 | start of the piece on the centre line, on the ground; it leaves along +X and turns to +Y (Unreal: -Y) |
| ORRA-2915_RailSwitch_OldStub | primary | 6.01 x 4.47 x 1.5 | one-off | 54,557 | 6 | start of the piece on the centre line, on the ground; the main track runs along +X, the branch leaves to +Y (Unreal: -Y) |
| ORRA-1911_CargoPallet_CollarsJars | primary | 1.83 x 1.43 x 1.16 | one-off | 30,876 | 3 | centre of the underside of the pallet |
| ORRA-1912_StationPlatform_BackStair | primary | 4 x 3.07 x 3.35 | one-off | 40,058 | 15 | on the ground in the middle of the module; the track side is -Y (Unreal: +Y) |
| ORRA-1916_StationPavilion_KioskHalf | primary | 5.59 x 2.72 x 3.63 | one-off | 84,228 | 10 | middle of the platform module it stands on, on the floor; the front faces -Y (Unreal: +Y) |
| ORRA-1917_StationTimetable_RollerBlinds | primary | 1.54 x 0.62 x 2.81 | one-off | 18,694 | 4 | middle of the cabinet on the floor; the blinds face -Y (Unreal: +Y) |
| ORRA-1918_RailCarriage_LouvredVan | primary | 4.33 x 1.94 x 2.77 | one-off | 87,440 | 15 | on the ground under the middle of the carriage; the length runs along X. Put it on the centre line of the track: the wheels stand on rails with their head at 0.28 m |
| ORRA-1918_RailCarriage_LoadingPlate | companion | 1.14 x 0.93 x 0.14 | one-off | 3,996 | 1 | middle of the end that lies on the carriage floor; the plate points to -Y and goes down |
| ORRA-1919_LuggageTrolley_BrassHoops | primary | 1.71 x 0.86 x 1.89 | one-off | 24,192 | 10 | on the floor under the middle of the deck; the push bar points to +X |
| ORRA-1920_TrailShelter_SingleMast | primary | 4.01 x 4.02 x 3.67 | one-off | 59,784 | 7 | middle of the mast on the ground; the wind screen stands on the +Y side (Unreal: -Y) |
| ORRA-2401_Handcart_LiddedBox | primary | 2.59 x 1.34 x 1.67 | one-off | 39,510 | 7 | on the ground under the axle; the handles point to +X |
| ORRA-2402_FreightWagon_SheetedLoad | primary | 4.94 x 1.85 x 1.76 | one-off | 65,684 | 10 | on the ground in the middle of the wagon bed; the drawbar points to +X |
| ORRA-2403_Wheelbarrow_IronPan | primary | 1.91 x 0.69 x 0.82 | one-off | 13,516 | 5 | on the ground under the middle of the pan; the wheel points to +X |
| ORRA-2404_PushCart_GlassCase | primary | 1.82 x 1.44 x 2.4 | one-off | 35,468 | 12 | on the ground in the middle of the cart; people are served on the -Y side (Unreal: +Y), the handle points to -X |
| ORRA-2405_PassengerFerry_StormCabin | primary | 15.19 x 4.56 x 5.7 | one-off | 83,932 | 26 | on the waterline amidships; the bow points to +X |
| ORRA-2405_PassengerFerry_StormDoor | companion | 0.98 x 0.18 x 2.1 | one-off | 3,500 | 1 | hinge edge, bottom; the leaf points to +X, its outside is -Y. Turn it about Z |
| ORRA-2406_FishingSkiff_SprayHood | primary | 5.94 x 2.12 x 1.76 | one-off | 41,510 | 22 | on the waterline amidships; the bow points to +X |
| ORRA-2407_Riverboat_RainCurtains | primary | 9.76 x 2.78 x 2.83 | one-off | 52,404 | 37 | on the waterline amidships; the bow points to +X |
| ORRA-2408_HarborRowboat_KeelUp | primary | 4.01 x 1.88 x 1.04 | one-off | 24,736 | 7 | on the ground under the middle of the boat; the bow points to +X |
| ORRA-2409_OarRack_Roofed | primary | 3.12 x 1.27 x 2.4 | one-off | 41,251 | 9 | on the ground between the two posts; the oars are taken out towards -Y (Unreal: +Y) |
| ORRA-2410_Rudder_CopperDropBlade | primary | 2.08 x 0.96 x 2.35 | one-off | 13,752 | 5 | on the ground under the leading edge of the rudder; the blade points to +X |
| ORRA-2411_CargoPallet_SheetedRaised | primary | 1.51 x 1.27 x 1.09 | one-off | 32,213 | 4 | centre on the ground |
| ORRA-2412_StationPlatform_WeatherWall | primary | 4 x 3.61 x 3.21 | one-off | 42,776 | 5 | on the ground in the middle of the module; the track side is -Y (Unreal: +Y) |
| ORRA-2416_StationPavilion_RainGlass | primary | 5.54 x 2.39 x 3.01 | one-off | 48,488 | 13 | middle of the platform module it stands on, on the floor; the front faces -Y (Unreal: +Y) |
| ORRA-2417_StationTimetable_HoodedPillar | primary | 1.52 x 1.52 x 2.94 | one-off | 39,098 | 4 | middle of the pillar on the floor; the hand wheel is on -Y (Unreal: +Y) |
| ORRA-2418_RailCarriage_SheetedWagon | primary | 4.33 x 1.85 x 1.8 | one-off | 85,128 | 14 | on the ground under the middle of the carriage; the length runs along X. Put it on the centre line of the track: the wheels stand on rails with their head at 0.28 m |
| ORRA-2419_LuggageTrolley_FoldingHood | primary | 2.14 x 1.08 x 1.61 | one-off | 30,952 | 9 | on the floor under the middle of the deck; the push bar points to +X |
| ORRA-2420_TrailShelter_CrossWall | primary | 4.12 x 4.12 x 3.61 | one-off | 47,979 | 8 | middle of the central post on the ground |
| ORRA-2901_Handcart_SpindleSides | primary | 2.46 x 1.34 x 0.97 | one-off | 42,179 | 10 | on the ground under the axle; the handles point to +X |
| ORRA-2902_FreightWagon_LadderSides | primary | 5.43 x 1.85 x 1.91 | one-off | 77,960 | 13 | on the ground in the middle of the wagon bed; the drawbar points to +X |
| ORRA-2903_Wheelbarrow_MendedPlank | primary | 1.84 x 0.83 x 0.81 | one-off | 11,372 | 4 | on the ground under the middle of the barrow; the wheel points to +X |
| ORRA-2904_PushCart_CrutchLeg | primary | 1.94 x 1.18 x 2.19 | one-off | 61,314 | 12 | on the ground in the middle of the cart; people are served on the -Y side (Unreal: +Y), the handle points to -X |
| ORRA-2905_PassengerFerry_PatchedSail | primary | 15.26 x 4.68 x 9.95 | one-off | 89,706 | 29 | on the waterline amidships; the bow points to +X |
| ORRA-2906_FishingSkiff_OnLegs | primary | 5.94 x 2.87 x 1.5 | one-off | 60,454 | 21 | on the ground under the middle of the boat; the bow points to +X |
| ORRA-2907_Riverboat_PatchworkTunnel | primary | 10.08 x 2.57 x 2.71 | one-off | 84,090 | 34 | on the waterline amidships; the bow points to +X |
| ORRA-2908_HarborRowboat_Splinted | primary | 4.08 x 1.47 x 0.97 | one-off | 31,494 | 15 | on the waterline amidships; the bow points to +X |
| ORRA-2909_OarSet_MendingBench | primary | 2.9 x 1.48 x 2.32 | one-off | 21,724 | 9 | on the ground under the middle of the bench; the work side is -Y (Unreal: +Y) |
| ORRA-2910_Rudder_RepairFrame | primary | 1.34 x 1.55 x 2.19 | one-off | 10,384 | 7 | on the ground under the leading edge of the rudder; the blade points to +X |
| ORRA-2911_CargoPallet_MendedStack | primary | 2.1 x 1.38 x 0.91 | one-off | 25,064 | 4 | on the ground under the middle of the stack |
| ORRA-2912_StationPlatform_TimberInfill | primary | 4.03 x 3.28 x 1.87 | one-off | 30,799 | 4 | on the ground in the middle of the module; the track side is -Y (Unreal: +Y) |
| ORRA-2916_StationPavilion_ProppedShakes | primary | 6.06 x 2.62 x 3.33 | one-off | 88,486 | 12 | middle of the platform module it stands on, on the floor; the front faces -Y (Unreal: +Y) |
| ORRA-2917_StationTimetable_OldDoor | primary | 1.77 x 1.15 x 2.97 | one-off | 24,107 | 6 | on the ground between the two posts; the board faces -Y (Unreal: +Y) |
| ORRA-2918_RailCarriage_SlattedVan | primary | 4.33 x 2.03 x 2.68 | one-off | 81,928 | 16 | on the ground under the middle of the carriage; the length runs along X. Put it on the centre line of the track: the wheels stand on rails with their head at 0.28 m |
| ORRA-2919_LuggageTrolley_OddWheels | primary | 2.41 x 1.02 x 1.23 | one-off | 34,522 | 8 | on the floor under the middle of the deck; the push frame points to +X, the pulling rope to -X |
| ORRA-2920_TrailShelter_BoatRoof | primary | 6.14 x 2.85 x 3.33 | one-off | 76,866 | 20 | on the ground in the middle of the floor; the open side is -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-1901_Handcart_MarketStand**: Handcart turned into a market stand: 1.60 x 0.82 m bed on 0.90 m wheels as on ORRA-0401, held level by two pairs of folded-down legs and wheel chocks. One side is let down as a counter at 0.90 m on two chains, a tent roof of striped cloth stands on four posts, 2.34 m high, 1.86 m headroom under its edge. Goods are part of the mesh.
* **ORRA-1902_FreightWagon_LowBed_RampDown**: Low-loading wagon waiting to be filled: cranked side timbers bring the bed down to 0.46 m between the wheels, a tail ramp 1.24 m long lies on the ground, the drawbar rests on a prop and the wheels are chocked. Two casks and three sacks are on board, one cask waits behind. 1.12 m wide bed, wheels 0.80 and 1.12 m, seat box at the front. No draught animal, because the brief names none.
* **ORRA-1903_Wheelbarrow_WickerTub**: Garden barrow at rest, full and waiting: an oval willow tub, 0.8 m long, on two slender shafts with a solid plank wheel. The tub lifts off the frame in the idea, not in the mesh. 1.9 m long, 0.67 m wide, handles at 0.63 m; the roots in the tub are part of the mesh.
* **ORRA-1904_PushCart_CopperUrn**: Small serving cart, 1.24 x 0.60 m, counter at 0.82 m as on ORRA-0404: a copper urn of 0.66 m with two brass taps over a little fire box with a glowing grate, stacked cups, jar and buns. A round parasol 2.36 m across stands in an iron ring at the back corner, 1.93 m clear below its edge. The chimney reaches 1.92 m, well below the cloth.
* **ORRA-1909_OarSet_RingStand**: Eight oars waiting for their boats, blades up in a round stand: cross feet, foot board with iron cups, double ring at 1 m. Three pairs carry a coloured band on the blade. Lengths 2.40 to 2.70 m as on ORRA-0409; the stand is 1.0 m across. A pot with grease for the leathers stands inside.
* **ORRA-1910_Rudder_OnSheerLegs**: Rudder waiting to be hung: a three-legged lifting frame of round poles, 3.2 m high, holds the green blade by a rope sling and two blocks. Blade 1.38 m high and 0.66 m wide, two iron straps, three pintles 0.44 and 0.54 m apart. The tiller lies ready on two timbers. The rope end is made fast on one leg.
* **ORRA-1905_PassengerFerry_RopeHauled**: Passenger ferry for a narrow crossing, waiting at the landing: a flat double-ended hull 9 x 3.8 m, deck 0.62 m above the water, draught 0.42 m. People haul it along a guide rope with a hand wheel and drum or with two wooden grips; it has no engine. Bench under a cloth roof on the +Y side with 2.3 m headroom, less under the lantern, railing 1.05 m high, four mooring posts. The two boarding ramps are separate leaves.
* **ORRA-1905_PassengerFerry_RopeHauled_Ramp**: Boarding ramp of the rope ferry ORRA-1905, 1.9 x 2.7 m, with foot battens and three strap hinges. Put it on hinge_a, a second one turned by 180 degrees on hinge_b. Level is 0 degrees, +6 degrees (Blender, about Y) reaches a landing 0.40 m above the water, -65 degrees is the sailing position.
* **ORRA-1905_PassengerFerry_RopeHauled_Rope6m**: Guide rope for the ferry ORRA-1905, 6 m, 31 mm thick, hanging through by 5 cm. Pieces join end to end on the points rope_a and rope_b of the ferry and on the shore post. No collision.
* **ORRA-1905_PassengerFerry_RopeHauled_ShorePost**: Shore end of the ferry rope: timber frame weighted with stones, a drum with a pawl wheel that keeps the rope taut. The rope leaves 0.72 m above the ground, so on a landing 0.40 m above the water it meets the ferry at the right height. 1.9 m long, 1.23 m high.
* **ORRA-1906_FishingSkiff_OnTrestles**: Fishing skiff laid up ashore: 5.6 x 1.95 m as ORRA-0406 but smooth-planked and painted, on two trestles with sacking pads. A waxed cover over a ridge pole is laced down forward and rolled back over the stern half, so thwarts, floorboards and the two oars can be seen. The keel stands 0.46 m, the gunwale about 1.4 m above the ground. To float it use one of the other skiffs.
* **ORRA-1907_Riverboat_LanternRoof**: Covered riverboat waiting for guests, 9.4 x 2.4 m, draught 0.36 m: smooth green hull with a cream strake, eight turned posts, a varnished roof with a raised glazed lantern, curtains tied back, benches on both sides of a laid table. It is held by two poles pushed into the river bed; they reach 1.15 m below the waterline. People come aboard over the bow deck and go down a step to the first posts. Headroom above the floor boards 2.4 m in the middle and 2.15 m under the end beams.
* **ORRA-1907_Riverboat_BoardingPlank**: Boarding plank, 2.6 x 0.72 m, foot battens every 0.38 m, a rope rail on one side, two small rollers at the shore end that let it move with the boat. Made for the riverboat ORRA-1907, fits any deck.
* **ORRA-1908_HarborRowboat_Ready**: Harbor rowboat kept ready for use: the 3.8 x 1.4 m boat of ORRA-0408 with smooth varnished sides, white bottom, grab lines all round, two iron lifting rods, oars lashed along the thwarts and a small water cask. It hangs on the davits or floats. Water inside the hull must be masked in Unreal.
* **ORRA-1908_HarborRowboat_Davits**: Pair of curved iron davits on stone feet, 2.45 m high, reaching 1 m over the edge, with block tackle, cleats and coiled falls. The rowboat ORRA-1908 hangs on the point `boat`, its waterline 0.58 m above the quay.
* **ORRA-1913_RailStraight_EndStop**: End of a siding, 4 m: the track of ORRA-0413 runs into a timber stop weighted with stones. Its padded beam stands at 0.80 m, the buffer height of the carriages, 2.53 m from the start; a carriage of this set stands with its middle at x = 0.36 m or further back. White and red disc, small lamp. Only the start joins other track.
* **ORRA-1914_RailCurve_FootCrossing**: Curve of ORRA-0414 with a boarded foot crossing in the middle: planks between and beside the rails, 1.96 m wide, flush with the rail head, and a ramp of 1.25 m on each side down to the ground. Four white posts with a red band stand 1.52 m from the centre line; the chains are hooked back, the way is open.
* **ORRA-1915_RailSwitch_BranchLamp**: Switch with the geometry of ORRA-0415, but set and locked for the branch: the blades lie the other way, the weight of the lever lies back and a chain with a lock holds it. A signal with a red and a white pair of discs and a lamp, 1.97 m high, stands 1.78 m from the centre line and is joined to the lever by a rod. Boarded walk of 0.5 m beside the blades. Nothing moves; it is a visual piece.
* **ORRA-2413_RailStraight_CrossDrain**: Straight track, 4 m, for wet ground: a stone drain 0.40 m wide crosses under the rails, which are carried there by two tarred timbers with tie rods. An iron grating lies between the rails, a sheet of water stands in the drain. The floor of the drain lies level with the ground, the slabs reach 7.5 cm below it: press the landscape down a little under the piece. Tarred sleepers. Joins ORRA-0413 at both ends.
* **ORRA-2414_RailCurve_CheckRailGutter**: Curve of ORRA-0414 made for a wet shore: tarred sleepers, a check rail bolted beside the inner rail, three tie bars that hold the gauge, and a gutter of hollow stones with a kerb along the outer foot of the bank. The gutter carries a thin sheet of water to a grate at the end. It lies 1.19 to 1.67 m from the centre line on the right-hand side; the plain pieces have none.
* **ORRA-2415_RailSwitch_HoodedLever**: Switch of ORRA-0415 for a wet and salty place, set for the main track. The lever stands in a small housing with tarred walls and a copper roof with gutter and spout, open towards the track; the throw rod runs in a covered wooden trough and iron plates lie over the rods between the blades. Tarred sleepers and a sand box with a sloping lid. The housing ends 0.70 m from the outer face of the nearest rail, clear of the carriages of this set. Nothing moves.
* **ORRA-2913_RailStraight_ShortRails**: Straight track, 4 m, kept going piece by piece: the right-hand rail is made up of three lengths joined with bolted bars of different size, extra short timbers lie under both joints, three sleepers are new and pale, one old one is held together with iron straps. Fresh stone lies in small heaps, a worn sleeper was left beside the bed on the +Y side. Joins ORRA-0413 at both ends.
* **ORRA-2914_RailCurve_ShoredRail**: Curve of ORRA-0414 that has moved and was held again: stakes and wedges at the outer sleeper ends with a plank behind them, iron props against the outer rail, two sleepers replaced by pairs of stone blocks with a tie bar, two new sleepers. The outer rail and its joints lie where they lie on the plain curve; stakes reach 0.36 m above the ground.
* **ORRA-2915_RailSwitch_OldStub**: Switch of an older kind that is still in use, on the geometry of ORRA-0415. It has no blades: the first 1.69 m of both rails swing together on slide plates and point at the main or at the branch rails; here they are set for the main track. A tall hand lever stands in an iron hoop with a pin on a chain. New sleepers, straps and one joint bar show the repairs. Nothing moves.
* **ORRA-1911_CargoPallet_CollarsJars**: Cargo pallet of ORRA-0411 open for unpacking: two stacked collars with iron corner hinges, twenty-one glazed jars bedded in straw, three places empty. The lid leans against the short side, the third collar lies folded flat in front of it with two jars beside. Pallet 1.20 x 0.90 m, collars up to 0.54 m, lid up to 1.2 m.
* **ORRA-1912_StationPlatform_BackStair**: Platform module of 4 x 3 m, 0.80 m high, with the same ends and the same track edge as ORRA-0412, and a stair of five risers of 16 cm let into the back, 1.6 m wide. Railings on three sides, a lamp post with a bell, a luggage scale with a brass beam. Between the stair and the track edge 1.76 m stay free. The two open ends show rough fill as on the plain module.
* **ORRA-1916_StationPavilion_KioskHalf**: Waiting pavilion in two halves, 4.8 m long: a kiosk with a serving hatch, flap up, shelves with jars, an urn and bread, and an open niche with a bench under a lamp and a glazed end screen. Hipped roof of copper sheet with standing seams, stove pipe. It stands on the back half of the platform and needs two modules side by side under it: 1.17 m stay free between its front and the track edge, 0.87 m in front of the counter. Headroom 2.4 m under the ceiling edge, 2.1 m under the flap. The door is modelled closed.
* **ORRA-1917_StationTimetable_RollerBlinds**: Timetable cabinet with four roller blinds behind glass, 1.2 m wide, 2.8 m high with its lamp. Each blind has a crank on the right-hand side and carries only pictures: a mark for the line and a row of filled and open dots over tick marks, no writing. The side door stands open so that the rollers can be seen. Narrow desk board in front.
* **ORRA-1918_RailCarriage_LouvredVan**: Small rail van for fruit, waiting at the platform: louvred sides in cream and green, the double doors on the -Y side folded back against the body, those on the other side closed. Slatted crates with fruit stand at both ends, the middle is free, a lantern hangs under the roof. Buffers at 0.80 m and 2.166 m from the middle, floor at 0.90 m, the same as ORRA-0418. Couple at a distance of 4.33 m.
* **ORRA-1918_RailCarriage_LoadingPlate**: Loading plate between a carriage and the platform, 1.0 m wide, 0.92 m long, three cleats and two grips. With its pivot on the carriage floor (0.90 m) at y = -0.60 it reaches the platform of ORRA-0412 at 0.80 m, 0.52 m behind the edge.
* **ORRA-1919_LuggageTrolley_BrassHoops**: Luggage trolley of the better sort: the deck of ORRA-0419 (1.56 x 0.80 m, 0.42 m high) with a carpet, two brass hoops joined by a rail, push bar at 1.12 m, brass wheels with leather tyres. Three garment bags hang on it, with cases, a hat box and an umbrella. 1.88 m high.
* **ORRA-1920_TrailShelter_SingleMast**: Trail shelter on a single mast: a conical shake roof, 3.96 m across, carried by ten rafters and ten curved braces, a ring bench for eight people with a leaning back, a floor of flat stones in rings and a low woven screen against the wind. Headroom 2.1 m under the braces and rafters outside the bench; the braces come down only over the bench. Wave tile of the coast path, lantern, a walking stick and a pack.
* **ORRA-2401_Handcart_LiddedBox**: Handcart for wet weather on the wheels, axle and shafts of ORRA-0401: a tarred box with two sloping lids under a leather ridge strip, copper drip edges, mudguards, floor boards with gaps so that water runs out. The lid on the -Y side is raised on an iron stay, parcels and a case lie dry inside. Closed 1.17 m, with the lid up 1.67 m high.
* **ORRA-2402_FreightWagon_SheetedLoad**: Freight wagon of ORRA-0402 fitted out for rain and soft ground: solid tarred wheels with rims 12 cm wide, a tarred sheet roped over three crates, floor boards with open joints, low side boards, splash board in front of the bench, mudguards at the back and an iron drag shoe on a chain. Bed 2.90 x 1.24 m, floor at 0.93 m, wheels 0.84 and 1.10 m, 1.76 m high.
* **ORRA-2403_Wheelbarrow_IronPan**: Barrow for wet work: a riveted iron pan 0.95 x 0.65 m with drain holes, on a bent pipe frame with runners for legs, a broad iron wheel of 0.46 m under a mudguard and turned wooden grips. A tarred cover is laced over the front half and rolled back from the rest. 1.9 m long, handles at 0.64 m.
* **ORRA-2404_PushCart_GlassCase**: Pushcart for rainy days, 1.24 x 0.60 m, counter at 0.82 m as on ORRA-0404: bread, buns and jars stand dry in a brass-framed glass case with two shelves under a hipped copper roof. The gutter all round drains through a pipe at the back corner; copper mudguards, a striped rain awning over the customers with 1.62 m under its hanging edge, an oilcloth curtain rolled up at the back. 2.4 m high.
* **ORRA-2405_PassengerFerry_StormCabin**: Passenger ferry for rough water on the hull of ORRA-0405 (14 x 4.2 m, draught 0.80 m, boarding sill 1.22 m): a curved turtle-back foredeck sheds the spray, the long cabin has sloping sides, a three-sided front, roof gutters and a sill 0.14 m high. Flaps in the bulwark let water off the deck, treads and brass strips give a hold. The covered stern has roll-down curtains. The cabin door is a separate leaf. No drive is shown, because the brief does not say what moves boats in this world.
* **ORRA-2405_PassengerFerry_StormDoor**: Door leaf of the storm ferry ORRA-2405, 0.97 x 2.10 m, with a brass-framed round light and a copper drip edge. Put it on the point `cabin door`: Blender yaw -90 degrees is shut, -180 degrees stands open to the stern.
* **ORRA-2406_FishingSkiff_SprayHood**: Fishing skiff for open coast, hull lines of ORRA-0406 (5.6 x 1.95 m): tarred lapped planks with an ochre and a black strake, a hood of oiled cloth on five hoops over the bow half, laced down outside, raised wash boards aft, a hand pump, a keg and a bag in the dry. The hood stands 1.36 m above the water at its open end. Water inside the hull must be masked in Unreal.
* **ORRA-2407_Riverboat_RainCurtains**: Covered riverboat for rain, 9.2 x 2.3 m, draught 0.34 m, with flat bottom and tarred sides: a barrel roof of narrow tarred boards with copper edges and gutters, boarded ends with round lights and an open doorway 0.94 m wide, and curtains of oiled cloth in four bays on each side, here down, half up and rolled up. Benches along both sides, 2.3 m headroom at the walls and 2.5 m in the middle. People come aboard over the end decks and go down a step to the doorways. A pole lies on the roof.
* **ORRA-2408_HarborRowboat_KeelUp**: Harbor rowboat of 3.8 x 1.4 m laid keel up for the wet season: tarred bottom, two bilge rails, iron strip on the keel, brass drain plug, painted top strakes. It rests on two baulks 0.30 m above the ground so that air passes under it, the oars lie dry inside, a tar pot stands beside it. 1.04 m high. The rowboat ORRA-0408 is the same size, right side up.
* **ORRA-2409_OarRack_Roofed**: Oar rack under its own roof for a wet quay: six oars of 2.6 m lie on leather-covered arms in four tiers, a boat hook on the fifth. Tarred frame on stone feet, boarded back, shake roof with copper edge and gutter that sheds the water behind the rack. 3.1 m wide, 2.36 m high.
* **ORRA-2410_Rudder_CopperDropBlade**: Drop-blade rudder for shallow, salty water, hung on a tarred post by its own brass pins (pin pitch 0.64 m as on ORRA-0410): two tarred cheeks hold a narrow blade 1.4 m long that is covered with overlapping copper sheets, two of them green with age. A rope over a small roller holds the blade half raised. Iron-free fittings. 2.3 m high with the tiller. It belongs to no boat of this batch.
* **ORRA-2411_CargoPallet_SheetedRaised**: Cargo pallet for a wet quay, 1.20 x 0.90 m as ORRA-0411, but on six iron-shod feet with the deck at 0.30 m and wide gaps so that water runs through. Five crates under a tarred sheet that peaks in the middle and sheds the rain; two ropes with stone weights hold it. 1.08 m high.
* **ORRA-2412_StationPlatform_WeatherWall**: Platform module for an exposed shore, 4 x 3 m, 0.80 m high, with the ends and the track edge of ORRA-0412: a ribbed dark strip that does not get slippery, a drain channel with iron gratings behind it, and a weather wall 1.06 m high along the back with copper spouts, a hand rail and a lamp. 2.56 m of the depth stay free. The two open ends show rough fill. One spout runs into a stone basin at the back.
* **ORRA-2416_StationPavilion_RainGlass**: Waiting pavilion of green iron and glass for windy, rainy places, 4.9 m long: curved glass roof, glazed back and ends, two glazed screens in front that leave an opening of 2.3 m, duckboards, a long and a short bench. A copper gutter runs along the front edge and drains over two rain chains into stone basins. It stands on the back half of the platform and needs two modules side by side under it: 1.16 m stay free between the front and the track edge, 0.45 m at the two basins. Headroom 2.3 m at the gutter.
* **ORRA-2417_StationTimetable_HoodedPillar**: Timetable for wet weather: a glazed pillar 0.92 m across under a wide copper hood with a gutter, 2.9 m high. Behind the glass a drum carries boards with pictures and rows of dots, no writing; a brass hand wheel below it is meant for turning the drum, which is fixed in the mesh. Six bays of glass, two boarded on the weather side.
* **ORRA-2418_RailCarriage_SheetedWagon**: Low-sided rail wagon with a tarred sheet over a ridge beam, roped down to rings. On the -Y side the sheet is turned back over one half and that side board is let down, so casks and crates can be seen. Tarred boards with open joints, floor at 0.90 m, buffers at 0.80 m and 2.166 m from the middle as on ORRA-0418. Couple at a distance of 4.33 m. 2.05 m high above the ground.
* **ORRA-2419_LuggageTrolley_FoldingHood**: Luggage trolley for rain: the deck of ORRA-0419 (1.56 x 0.80 m, 0.42 m high) with open joints, a folding hood of waxed cloth on five hoops that covers the back half, folding iron stays, mudguards over four spoked wheels, push bar at 1.04 m. Cases under the hood, one case and a hat box in front. 1.6 m high.
* **ORRA-2420_TrailShelter_CrossWall**: Shelter for an open coast path where the wind turns: four boarded and glazed walls in a cross under a pyramid roof of copper sheet, 4.0 x 4.0 m, with a bench in each quarter, so one side is always in the lee. Every quarter is open to two sides; headroom 2.2 m above the floor at the eave. Floor of nine flat stones, wave tile of the coast path, two lanterns.
* **ORRA-2901_Handcart_SpindleSides**: Old handcart with turned spindle sides on the axle and shafts of ORRA-0401. The -Y wheel comes from another cart (eight thick spokes, worn blue paint), the broken shaft carries a new arm in three iron bands, one top rail is scarfed, two spindles are replaced by sticks and two by rope. Boards from three sources, a tin patch on the back.
* **ORRA-2902_FreightWagon_LadderSides**: Old freight wagon with slanting ladder sides on the frame of ORRA-0402 (bed 2.90 x 1.24 m, floor 0.93 m). Scarfed drawbar in three bands, a sill between bolted iron plates, new boards among old ones, one top rail replaced by a bare pole, a red front wheel from another wagon and a spare wheel tied to the tail. Loaded with sacks, casks, a crate, a rolled sail and squash.
* **ORRA-2903_Wheelbarrow_MendedPlank**: Old barrow, still used to carry stones: solid plank wheel of 0.46 m with one new plank, boards from different sources and a green one from a boat, copper patch, one leg of wood and one forged from iron strap. The broken handle has a new one tied beside it. 1.7 m long, handles at 0.64 m.
* **ORRA-2904_PushCart_CrutchLeg**: Old pushcart with a tray, counter at 0.82 m, held together by whatever was at hand: a spoked and a solid wheel, a small iron wheel under the front end, a forked branch instead of one leg, an old oar as an awning post. The striped awning has four patches; 1.70 m under its hanging edge. Fruit in baskets, jars, a brass scale on the rail.
* **ORRA-2905_PassengerFerry_PatchedSail**: Old passenger ferry under sail, same hull lines, deck height (0.78 m) and boarding places as ORRA-0405. One mast with a splint, yard, boom and a red-brown lugsail with six patches; new strakes and copper patches in the hull, a cabin aft with one window boarded up, rope fenders, benches on deck. The sail is one mesh with the boat and stands to the port side (+Y). 9.0 m high above the water.
* **ORRA-2906_FishingSkiff_OnLegs**: Old fishing skiff (5.6 x 1.95 m, lines of ORRA-0406) drawn up on the shore: she stands on three rollers over two planks and on two poles lashed to her sides. New strakes of raw pine, copper patches, three frames doubled, a splint on the gunwale, a new thwart, one oar with a rope binding, an old sail rolled up on top. Tar pot, box and spare boards beside her.
* **ORRA-2907_Riverboat_PatchworkTunnel**: Old covered riverboat, 9.2 x 2.3 m, hull lines of ORRA-0407: a tunnel of canvas on seven bent hoops, sewn from many pieces (canvas, sailcloth, oilcloth, awning cloth); on the -Y side the middle part is rolled up, that is the way in. New strakes and metal patches in the hull, a bench on one side, boards on crates on the other. Headroom 2.3 m in the middle.
* **ORRA-2908_HarborRowboat_Splinted**: Old harbor rowboat, 3.8 x 1.4 m, lines of ORRA-0408: worn blue strakes over tar, new pieces of planking in raw pine, copper patches, a splint tied on the gunwale, two doubled frames, one new thwart, a thick old rope round the bow, two oars that do not match, one with a splint, and a tin bailer. Water inside the hull must be masked in Unreal.
* **ORRA-2909_OarSet_MendingBench**: Bench where the oars of the harbour are mended: a new pine shaft, still square, is scarfed to an old blade and held by two wooden screw clamps. Behind it a rack with a bound oar, one with a copper sleeve and a raw shaft; a broken blade on the shelf, plane, mallet, glue pot, shavings. 2.9 m long, bench top at 0.80 m, 2.3 m high with the oars in the rack.
* **ORRA-2910_Rudder_RepairFrame**: Old rudder, 1.95 m, standing in a repair frame: two old planks and a new one of raw pine held by iron straps, the cracked stock between two bolted plates, copper patches. Pin pitch 0.64 m as on ORRA-0410. The tiller lies in front, with offcuts and a hammer. 2.2 m high.
* **ORRA-2911_CargoPallet_MendedStack**: Five cargo pallets of the size of ORRA-0411 (1.20 x 0.90 m) that are being rebuilt: new boards among old ones, one from a painted boat, runners with splints and iron bands. The top one lacks three boards, a hammer and nails lie on it; a sixth, broken pallet leans on the end as a source of boards, sawn timber lies on the other side. Stack 0.72 m high.
* **ORRA-2912_StationPlatform_TimberInfill**: Old platform module, 4 x 3 m, 0.80 m high, with the ends and the track edge of ORRA-0412: the middle of the stone platform has fallen out and is bridged by a timber deck on nine posts, 1.8 m long, held to the stone with iron cramps. Under it lies a bank of earth and rubble, held at the back by old boards, so that nobody can look through. One end is relaid in setts and bricks. A rough railing stands at the back of the timber part. The top is level at 0.80 m, the two ends show rough fill.
* **ORRA-2916_StationPavilion_ProppedShakes**: Old waiting pavilion built against a stone wall that is older still: shake roof with a copper sheet and a tarred cloth over two holes, one post renewed on a stone block, one with a new foot, a raking prop at the corner (+X), one end boarded with planks from many sources, an old blue door as the other end wall, a plank bench on three stones. Roof 5.2 x 2.3 m, 3.3 m high, headroom 2.3 m under the beam. With wall and prop it is 6.1 m long: lay two platform modules side by side under it. The copper sheet leaks: a bucket stands under it.
* **ORRA-2917_StationTimetable_OldDoor**: Timetable of an old halt, made from a blue door on two posts that do not match (a timber and an iron pipe). Six rows: a hanging board with a picture and up to four coloured discs on nails, no writing. Hinges and door knob are still there; a small shake roof with a copper patch, a lamp and a bell. 2.9 m high, 1.8 m wide.
* **ORRA-2918_RailCarriage_SlattedVan**: Old rail van with closed boards below and open slats above, 3.6 x 1.7 m, floor at 0.90 m, buffers at 0.80 m and 2.166 m from the middle as on ORRA-0418 (couple at 4.33 m). Truss rods hold the tired frame, one sole bar is scarfed, one wheel is a spoked one from another wagon, boards of many ages, a tarred cloth roof with patches of canvas and copper. The gate of odd planks is open on the -Y side (doorway 1.12 m) and closed on +Y.
* **ORRA-2919_LuggageTrolley_OddWheels**: Old luggage trolley, deck 1.56 x 0.80 m at 0.42 m as ORRA-0419, built up again from leftovers: four wheels of four kinds (solid, spoked, two of iron), boards of three sources, sticks as side stakes and a piece of a garden gate as push frame, 1.08 m high. A rope with a wooden grip serves for pulling. Cases, a roll and a sack tied down.
* **ORRA-2920_TrailShelter_BoatRoof**: Coast-path shelter roofed with an old boat, 5.8 x 2.5 m, laid keel up on a stone wall and three posts that do not match (a timber, an oar bound to a pole, a new pine post). New strakes, copper and tarred patches, moss on the bottom; inside the ribs and two thwarts can be seen. Plank bench on three stones, wave tile of the coast path, lantern, basket. Floor 3.7 x 1.9 m, headroom at the open side 2.1 m or more between the posts, 3.3 m high.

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
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenClay_CarpetGreen | 1.0 | 1024 px | 0.42 x 0.6 x 0.46, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullBlack | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_PineRaw_Seasoned | 1.0 | 1024 px | 0.76 x 0.84 x 1, everywhere |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_Oiled | 1.0 | 1024 px | 0.84 x 0.77 x 0.6, everywhere |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SailTanned_NewPatch | 1.0 | 1024 px | 1.55 x 1.75 x 1.8, everywhere |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Tarred | 2.0 | 2048 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_TrackBallast | 1.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WaxedCanvas_Tarred | 1.0 | 1024 px | 0.5 x 0.5 x 0.52, everywhere |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 30 passed clean, 37 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1902_FreightWagon_LowBed_RampDown: uv_area: 384 of 69096 triangles (0.56%) have no UV area
* ORRA-1902_FreightWagon_LowBed_RampDown: texel_density: M_BM_RopeFibre: 4.94x the density its 0.125 m tile implies
* ORRA-1904_PushCart_CopperUrn: uv_area: 208 of 32034 triangles (0.65%) have no UV area
* ORRA-1909_OarSet_RingStand: texel_density: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies
* ORRA-1910_Rudder_OnSheerLegs: texel_density: M_BM_RopeFibre: 2.37x the density its 0.125 m tile implies
* ORRA-1908_HarborRowboat_Ready: texel_density: M_BM_RopeFibre: 2.63x the density its 0.125 m tile implies
* ORRA-1908_HarborRowboat_Davits: texel_density: M_BM_RopeFibre: 2.4x the density its 0.125 m tile implies
* ORRA-1913_RailStraight_EndStop: degenerate_triangles: 4 of 36032 triangles have (near) zero area
* ORRA-1914_RailCurve_FootCrossing: degenerate_triangles: 4 of 37622 triangles have (near) zero area
* ORRA-1915_RailSwitch_BranchLamp: degenerate_triangles: 4 of 60678 triangles have (near) zero area
* ORRA-2413_RailStraight_CrossDrain: degenerate_triangles: 4 of 30528 triangles have (near) zero area
* ORRA-2414_RailCurve_CheckRailGutter: degenerate_triangles: 4 of 32916 triangles have (near) zero area
* ORRA-2415_RailSwitch_HoodedLever: degenerate_triangles: 4 of 60302 triangles have (near) zero area
* ORRA-2913_RailStraight_ShortRails: degenerate_triangles: 4 of 28628 triangles have (near) zero area
* ORRA-2914_RailCurve_ShoredRail: degenerate_triangles: 4 of 33667 triangles have (near) zero area
* ORRA-2915_RailSwitch_OldStub: degenerate_triangles: 4 of 54557 triangles have (near) zero area
* ORRA-1911_CargoPallet_CollarsJars: texel_density: M_BM_RopeFibre: 3.06x the density its 0.125 m tile implies
* ORRA-1912_StationPlatform_BackStair: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies
* ORRA-1918_RailCarriage_LouvredVan: pivot: origin is 0.257 m outside the bounds
* ORRA-1918_RailCarriage_LouvredVan: uv_area: 790 of 87440 triangles (0.90%) have no UV area
* ORRA-2401_Handcart_LiddedBox: uv_area: 198 of 39510 triangles (0.50%) have no UV area
* ORRA-2402_FreightWagon_SheetedLoad: texel_density: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies
* ORRA-2403_Wheelbarrow_IronPan: texel_density: M_BM_RopeFibre: 3.61x the density its 0.125 m tile implies
* ORRA-2408_HarborRowboat_KeelUp: texel_density: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies
* ORRA-2409_OarRack_Roofed: texel_density: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies
* ORRA-2410_Rudder_CopperDropBlade: texel_density: M_BM_RopeFibre: 2.64x the density its 0.125 m tile implies
* ORRA-2411_CargoPallet_SheetedRaised: texel_density: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies
* ORRA-2418_RailCarriage_SheetedWagon: pivot: origin is 0.257 m outside the bounds
* ORRA-2418_RailCarriage_SheetedWagon: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies
* ORRA-2419_LuggageTrolley_FoldingHood: uv_area: 312 of 30946 triangles (1.01%) have no UV area
* ORRA-2419_LuggageTrolley_FoldingHood: degenerate_triangles: 6 of 30952 triangles have (near) zero area
* ORRA-2901_Handcart_SpindleSides: uv_area: 518 of 42179 triangles (1.23%) have no UV area
* ORRA-2901_Handcart_SpindleSides: texel_density: M_BM_RopeFibre: 2.45x the density its 0.125 m tile implies
* ORRA-2902_FreightWagon_LadderSides: uv_area: 508 of 77960 triangles (0.65%) have no UV area
* ORRA-2902_FreightWagon_LadderSides: texel_density: M_BM_RopeFibre: 2.94x the density its 0.125 m tile implies
* ORRA-2903_Wheelbarrow_MendedPlank: texel_density: M_BM_RopeFibre: 3.5x the density its 0.125 m tile implies
* ORRA-2906_FishingSkiff_OnLegs: texel_density: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies
* ORRA-2909_OarSet_MendingBench: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-2912_StationPlatform_TimberInfill: texel_density: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies
* ORRA-2917_StationTimetable_OldDoor: uv_area: 144 of 24107 triangles (0.60%) have no UV area
* ORRA-2918_RailCarriage_SlattedVan: pivot: origin is 0.257 m outside the bounds
* ORRA-2919_LuggageTrolley_OddWheels: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-2920_TrailShelter_BoatRoof: texel_density: M_BM_RopeFibre: 2.48x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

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
