# Batch_015 - Vehicles and travel scenery

Twenty families, rows 0401 to 0420: carts, boats, a narrow-gauge station and a trail shelter. All of it is scenery: nothing rolls, floats or steers.

## Rules for this set

* **Pivots.** Carts and buildings: centre at ground level. Boats: centre at the **water line**, so put the pivot on the water surface. Track: start of the centre line at ground level, pieces run along +X.
* **Water inside hulls.** The boats are open and the sea plane will show inside them. Mask the water in Unreal (for example a simple mask volume or a stencil on the hull floor). The meshes do not do this.
* **No engine, no animals, no fuel.** The brief does not say how boats and trains are moved in this world. The ferry's funnel is therefore a separate mesh (`ORRA-0405_PassengerFerry_Funnel`) and there is no engine for the carriage. Use the funnel only if boats in Orra burn fuel.
* **No writing.** The timetable has marks, tick lines and cards without words, because the brief does not say how time is told.
* The ring with sun and waves on the ferry, the cart and the station is our own mark for this travel set. It has no story meaning.

## Track geometry

| Measure | Value |
|---|---|
| Gauge | 0.76 m |
| Rail head above ground | 0.28 m |
| Straight 0413 | 4 m, companion 2 m |
| Curve 0414 | radius 12 m, 22.5 degrees, ends at x 4.592, y 0.913 m |
| Switch 0415 | main line 6 m; branch ends at x 5.839, y 1.430 m, turned by 22.5 degrees |
| Track centre in front of the platform 0412 | y = -2.50 m from the platform's pivot |
| Carriage 0418 to carriage 0418 | 4.33 m |

Y is given as in the FBX; in Unreal its sign is turned round.

## What goes together

| Use | Pieces |
|---|---|
| Station | 0412 with its steps, 0413 to 0415, 0416 to 0419 |
| Harbor | 0405 to 0411, with the cradle ORRA-0090 and the floating pontoon ORRA-0088 |
| Market | 0401 with the canopy ORRA-0380, 0404 |
| Road and farm | 0402, 0403 |
| Coast path | 0420 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0401_Handcart | primary | 2.47 x 1.33 x 0.9 | one-off | 18,912 | 9 | on the ground under the axle; the handles point to +X |
| ORRA-0402_FreightWagon | primary | 4.97 x 1.84 x 1.7 | one-off | 49,044 | 11 | on the ground in the middle of the wagon bed; the drawbar points to +X |
| ORRA-0403_Wheelbarrow | primary | 1.79 x 0.69 x 1.51 | one-off | 10,036 | 4 | on the ground under the middle of the tray; the wheel is on +X |
| ORRA-0404_MarketPushcart | primary | 1.74 x 1.24 x 2.25 | one-off | 54,832 | 9 | on the ground in the middle of the box; the goods face -Y (Unreal: +Y), push it by the handle on -X |
| ORRA-0406_FishingSkiff | primary | 5.94 x 2.08 x 1.37 | one-off | 41,960 | 18 | on the waterline amidships; the bow points to +X |
| ORRA-0408_HarborRowboat | primary | 4.01 x 1.44 x 0.94 | one-off | 33,056 | 15 | on the waterline amidships; the bow points to +X |
| ORRA-0409_OarSet | primary | 2.6 x 1.13 x 0.57 | one-off | 7,096 | 3 | centre on the ground |
| ORRA-0410_BoatRudder | primary | 1.61 x 0.92 x 2.23 | one-off | 5,840 | 3 | on the ground under the rudder's leading edge |
| ORRA-0405_PassengerFerry | primary | 15.22 x 4.61 x 7 | one-off | 110,580 | 26 | on the waterline amidships; the bow points to +X, the side with the ladder is -Y |
| ORRA-0407_CoveredRiverboat | primary | 11.98 x 2.55 x 2.85 | one-off | 60,624 | 21 | on the waterline amidships; the bow points to +X |
| ORRA-0412_StationPlatform | primary | 4 x 3.08 x 0.8 | one-off | 15,750 | 1 | on the ground in the middle of the module; the track side is -Y (Unreal: +Y) |
| ORRA-0413_RailStraight | primary | 4 x 2.3 x 0.28 | one-off | 22,426 | 3 | start of the piece on the centre line, on the ground; the track runs along +X |
| ORRA-0414_RailCurve | primary | 5.03 x 3.13 x 0.28 | one-off | 25,978 | 7 | start of the piece on the centre line, on the ground; it leaves along +X and turns to +Y (Unreal: -Y) |
| ORRA-0415_RailSwitch | primary | 6.01 x 3.97 x 1.18 | one-off | 53,970 | 6 | start of the piece on the centre line, on the ground; the main track runs along +X, the branch leaves to +Y (Unreal: -Y) |
| ORRA-0411_CargoPallet | primary | 1.21 x 0.99 x 0.15 | one-off | 5,544 | 1 | centre of the underside |
| ORRA-0416_WaitingPavilion | primary | 5.67 x 3.35 x 3.5 | one-off | 70,132 | 7 | centre of the shelter on the floor; long sides face -Y and +Y |
| ORRA-0417_TimetableBoard | primary | 2.12 x 0.68 x 2.47 | one-off | 34,172 | 3 | centre between the posts on the floor; the board faces -Y (Unreal: +Y) |
| ORRA-0418_FreightCarriage | primary | 4.33 x 1.93 x 2.78 | one-off | 58,762 | 5 | on the ground under the middle of the carriage; the length runs along X. Put it on the centre line of the track: the wheels stand on the rails of ORRA-0413 to 0415 |
| ORRA-0419_LuggageTrolley | primary | 2.04 x 0.81 x 1.02 | one-off | 18,946 | 6 | centre between the wheels on the ground; the draw bar points to +X |
| ORRA-0420_TrailWaystation | primary | 4.26 x 3.23 x 2.87 | one-off | 67,334 | 8 | centre of the shelter on the ground; the open side faces -Y (Unreal: +Y) |
| ORRA-0405_PassengerFerry_Funnel | companion | 1.35 x 1.36 x 1.61 | one-off | 4,056 | 1 | centre of the foot; put it on the `funnel` point of the ferry, 0.55 m behind amidships |
| ORRA-0412_StationPlatform_Steps | companion | 1.4 x 3.03 x 1.61 | one-off | 5,988 | 4 | on the ground at the end of the platform, middle; the steps go down along +X |
| ORRA-0413_RailStraight_2m | companion | 2 x 2.3 x 0.28 | one-off | 13,474 | 3 | start of the piece on the centre line, on the ground; the track runs along +X |
| ORRA-0411_CargoPallet_Sacks | companion | 1.21 x 0.99 x 0.68 | one-off | 21,876 | 2 | centre of the underside |

### Notes per asset

* **ORRA-0401_Handcart**: Two-wheeled handcart with a bed of 1.60 x 0.86 m, 2.45 m long with the handles, wheels 0.90 m. It stands on two legs. The top rails are 45 mm thick with their upper edge at z = 0.90 m: put the canopy ORRA-0380 there (same X and Y). Wheels are fixed.
* **ORRA-0402_FreightWagon**: Freight wagon, bed 2.58 x 1.18 m behind the driver's bench, 4.9 m long with the drawbar, floor at 0.93 m, wheels 0.84 and 1.10 m. Leaf springs at the back, turntable ring at the front, hand brake on the right side. No draught animal or harness is included, because the brief names none.
* **ORRA-0403_Wheelbarrow**: Farm wheelbarrow, 1.8 m long, 0.70 m wide, with a load of tilled earth and a spade standing in it. Wooden wheel with iron tyre, 0.46 m.
* **ORRA-0404_MarketPushcart**: Small market pushcart, 1.6 m long with the handle, 1.2 m wide under the awning, 2.3 m high, with folded cloth, small pots and thread reels in three trays. The painted ring with sun and waves is our own mark for this travel set and has no story meaning.
* **ORRA-0406_FishingSkiff**: Open fishing skiff, 5.6 x 1.95 m, ten lapped strakes, fore deck with mooring post, two oars, a heaped net with floats, a slatted fish box and two rope fenders on the right side. Gear is part of the mesh. Water inside the hull must be masked in Unreal.
* **ORRA-0408_HarborRowboat**: Harbor rowboat, 3.8 x 1.4 m, clinker built: nine lapped strakes each side with real thickness, eleven ribs, three thwarts and a stern seat with cushion. Four brass rowlocks; the oars are ORRA-0409. The cradle ORRA-0090 is made for boats of this size. Water inside the hull must be masked in Unreal, the mesh does not do that.
* **ORRA-0409_OarSet**: Two oars of 2.6 m with leather collars and red tips, a boat hook of 2.5 m, a paddle and a pair of brass rowlocks on a block, on two trestles. The rowlocks match ORRA-0408.
* **ORRA-0410_BoatRudder**: Wooden rudder of 1.95 m with three iron straps, pins and a tiller, standing in a yard frame: a repair yard or slipway prop. Pin pitch 0.48 and 0.64 m. It fits no boat of this batch exactly; the ferry has its own rudder.
* **ORRA-0405_PassengerFerry**: Passenger ferry, 14.4 x 4.3 m, 5 m high above the water, draught 0.80 m. Exterior model: the cabin has a floor, two benches and an open doorway at the back (0.80 m wide, 1.72 m high), the wheelhouse a wheel. Boarding gaps on both sides amidships, sill 1.22 m above the water: a floating pontoon (ORRA-0088) needs a step. No engine is shown; the funnel is a separate mesh, because the brief does not say what drives boats in this world. Leave it off for a towed, poled or cable ferry.
* **ORRA-0407_CoveredRiverboat**: Covered riverboat, 9.9 x 2.4 m, 2.5 m high above the water, draught 0.34 m, for quiet water: lapped planking, side benches with cushions, a waxed cloth roof on bent hoops, rolled side blinds, a steering oar and a pole on the roof. Headroom under the roof 2.1 m. Water inside the hull must be masked in Unreal.
* **ORRA-0412_StationPlatform**: Platform module, 4 x 3 m, 0.80 m high: coursed stone faces, edge stones, a dark warning strip of setts and paving. Put it end to end along X. The track centre line lies at y = -2.50 m, so 1.00 m from the face; the toe of the ballast runs 15 cm into the wall. The floor of the carriage ORRA-0418 is 10 cm above the platform. The two open ends show rough fill: close them with the step piece.
* **ORRA-0413_RailStraight**: Straight narrow-gauge track, 4 m, gauge 0.76 m, rail head 0.28 m above the ground, ballast 2.3 m wide. Pieces join end to end; each brings half of the rail joint. Scenery: nothing here drives a train.
* **ORRA-0414_RailCurve**: Curved narrow-gauge track, centre-line radius 12 m, 22.5 degrees, 4.71 m long. The end point is x 4.592, y 0.913 m. Four pieces make a quarter turn. Mirror it by rotating: used from the other end it turns the other way.
* **ORRA-0415_RailSwitch**: Switch for the narrow-gauge set: main track 6 m, branch on a 12 m radius to 22.5 degrees plus 1.35 m straight. Branch end x 5.839, y 1.430 m. Set for the main track: blades, crossing, check rails, rods and a lever with a counterweight. The parts do not move; it is a visual piece.
* **ORRA-0411_CargoPallet**: Timber cargo pallet, 1.20 x 0.90 m, 14.4 cm high, open on the two short sides for a lifting fork or bars, with four lashing rings. Stacks at 14.4 cm steps. The shipping crate ORRA-0382 is larger than one pallet and has its own skids; small crates, sacks and barrels fit.
* **ORRA-0416_WaitingPavilion**: Waiting pavilion for the middle of a platform, open on both long sides: two cast columns, a glazed draught screen in an H plan, slatted benches on both sides for ten people and a shake roof of 5.7 x 3.3 m. Headroom 2.5 m under the edge boards. On the platform ORRA-0412 (3 m deep) the roof reaches 15 cm over each edge and clears the carriage ORRA-0418. ORRA-0270 is the small three-sided street shelter.
* **ORRA-0417_TimetableBoard**: Free-standing timetable board, 2.1 m wide, 2.5 m high. It carries no writing: six lines with an enamel mark each, a card with faint ruled lines, and two brass rails with sliding pegs over 13 tick marks, one rail for leaving and one for arriving. The brief does not say how time is told in this world, so the ticks have no numbers.
* **ORRA-0418_FreightCarriage**: Small covered freight carriage for the 0.76 m track, 4.33 m over the buffers, 1.89 m wide, 2.96 m high above the ground. Sliding doors on both sides are shut and do not open. The slate panels are blank. Two carriages couple at 4.33 m centre to centre. How trains are pulled in this world is not in the brief, so there is no engine. On the 12 m curve the middle overhangs 4 cm to the inside.
* **ORRA-0419_LuggageTrolley**: Station luggage trolley with iron wheels, 1.56 x 0.80 m, deck 0.42 m high, front wheels on a turning plate, a rack at the back. Loaded with four cases, a hat box and a bed roll; the tag is blank. The handcart ORRA-0401 has two large wheels and shafts.
* **ORRA-0420_TrailWaystation**: Trail shelter with stone walls on three sides, an open timber front and a shake roof weighted with stones, 3.6 x 2.3 m, 2.8 m high in front, headroom 2.1 m under the beam. Inside: a bench on stone blocks, split logs, a shelf with lamp, jug and cups, coat pegs with a rope, two walking sticks. The tile on the right pier carries the wave sign of the coast path; it is a picture, not writing.
* **ORRA-0405_PassengerFerry_Funnel**: Optional funnel with a brass whistle and four stays for the ferry ORRA-0405. Use it only if boats in this world burn fuel; the brief does not say.
* **ORRA-0412_StationPlatform_Steps**: Four steps of 16 cm with iron hand rails that close the end of the platform ORRA-0412, 3 m wide, 1.4 m long. For the other end turn it by 180 degrees.
* **ORRA-0413_RailStraight_2m**: Straight narrow-gauge track, 2 m, gauge 0.76 m, rail head 0.28 m above the ground, ballast 2.3 m wide. Pieces join end to end; each brings half of the rail joint. Scenery: nothing here drives a train.
* **ORRA-0411_CargoPallet_Sacks**: The pallet with eleven filled sacks in three crossed layers, tied down with two ropes, 0.67 m high.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TrackBallast | 1.0 | 2048 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 10 passed clean, 14 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0401_Handcart: uv_area: 198 of 18912 triangles (1.05%) have no UV area
* ORRA-0401_Handcart: texel_density: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies
* ORRA-0402_FreightWagon: uv_area: 422 of 49044 triangles (0.86%) have no UV area
* ORRA-0403_Wheelbarrow: uv_area: 76 of 10036 triangles (0.76%) have no UV area
* ORRA-0404_MarketPushcart: texel_density: M_BM_DyedClothAtlas: 2.72x the density its 1.0 m tile implies
* ORRA-0406_FishingSkiff: degenerate_triangles: 162 of 41960 triangles have (near) zero area
* ORRA-0408_HarborRowboat: texel_density: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies
* ORRA-0413_RailStraight: degenerate_triangles: 4 of 22426 triangles have (near) zero area
* ORRA-0414_RailCurve: degenerate_triangles: 4 of 25978 triangles have (near) zero area
* ORRA-0415_RailSwitch: degenerate_triangles: 4 of 53970 triangles have (near) zero area
* ORRA-0418_FreightCarriage: pivot: origin is 0.257 m outside the bounds
* ORRA-0419_LuggageTrolley: texel_density: M_BM_RopeFibre: 4.23x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-0420_TrailWaystation: texel_density: M_BM_RopeFibre: 2.67x the density its 0.125 m tile implies
* ORRA-0413_RailStraight_2m: degenerate_triangles: 4 of 13474 triangles have (near) zero area
* ORRA-0411_CargoPallet_Sacks: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, water and materials are untested there.
* Wheels, doors, blades of the switch and rudders are fixed. A cart that is pushed or a door that opens needs its own version; tell me which.
* The step from the floating pontoon ORRA-0088 to the ferry's boarding gap is 1.22 m above the water. That needs a gangway or steps, which this batch does not contain.
* The ferry is an outside model. Its cabin has a floor, two benches and an open doorway, and nothing behind the windows that would bear a close look. The window glass is translucent (`M_BM_PaneGlass`): no Nanite on that part.
* The collision of all four boats is a floor and two side walls in short pieces, so a figure can stand inside. The thwarts of the skiff and the rowboat, the oars and the loose gear have no collision.
* The ballast of the track ends in a straight edge on both sides. On uneven ground cover that edge with grass or soil.
* Thin ropes use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0413_RailStraight` (4 m and 2 m), `0414_RailCurve` and `0415_RailSwitch`: the sawn end of the rail is closed over its whole height; before, the web was open. In `0413` and `0414` the marks on the rail head lie 1 mm deeper, so they no longer share a plane with it. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the bolts of `0402_FreightWagon` (12 and 45 mm), two clods in `0403_Wheelbarrow`, the brass strips of `0405_PassengerFerry`, the cross bar of `0409_OarSet` (35 mm), the brackets of `0417_TimetableBoard`, boards, steps, handles and lamp hooks of `0418_FreightCarriage` (the steps hung 88 mm below the sole) and rope, boards and pegs of `0420_TrailWaystation`. The free-standing mark on `0405_PassengerFerry`, `0407_CoveredRiverboat` and `0416_WaitingPavilion` has a thin bar behind it that carries sun and waves (they stood loose in the ring), and the columns of `0416_WaitingPavilion` reach their beam. The two lanterns of `0407_CoveredRiverboat` hang on a rod from the roof hoops; they hung in the air 7 cm below them. Two gaps one could look through are shut: between the boards of the barrow tray and in the corner piers of the waystation. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0416_WaitingPavilion` 19 mm shorter, `0418_FreightCarriage` 26 mm less deep.
