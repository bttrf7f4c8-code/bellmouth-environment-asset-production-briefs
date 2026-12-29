# Batch_023 - Water and town utilities: household and communal

Catalog rows **ORRA-0741 to ORRA-0760** (variant V2, small household installation) and **ORRA-1241 to ORRA-1260** (variant V3, large communal installation): 40 assets and their
companion pieces. They are the small and the large sister of the utilities set `ORRA-0241` to `0260` (Batch_010).

Each has its own structure and way of working, none is a scaled copy. The set follows the project owner's concept pictures: blue-green flanged mains, brown copper pipe with brass taps, red hand
wheels, dark green riveted iron, scrollwork lanterns, and the arched pump hall with basins, weirs, grating walk and ball-joint railing.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## How the pieces fit
* z = 0 is grade or floor. Wall pieces have their back on y = 0 and face -Y (Unreal +Y). Straight runs start at x = 0 and go along +X.
* **House pipe** `0747` to `0749`: two copper pipes, lower axis 45 mm in front of the wall; pieces of 1 m, 0.5 m (tap) and 0.4 m (stopcock) join end to end.
* **Main** `1247` to `1249`: pipe 0.80 m, flanges 1.04 m. Axis at z = 0.90 on `MainPipe_Saddle`; pieces join flange to flange. The bend ends at (0.95, 0.95); turn it about X or Y for risers.
* **Wash fountain** `1241`: 6 m basin along the wall; arcade bays of 3 m stand 2.05 m in front of the wall, one `ArcadeEnd` closes the row.
* **Channel** `1251`: 3 m trestle bays, channel bottom at 2.54 m, `Flume_SpoutEnd` at the end.
* **Wind machines** `0752`, `0753`, `1252`, `1253`: frame, turning head and rotor are separate meshes with their pivots on the axis; the manifest gives the seats. Turn heads about Z, rotors about their shaft.

## Pump hall `1260`
Ten parts, 4 m raster along +X, centre line at y = 0, 12.6 m between the ribs, 8.3 m high.

| Part | Where |
|---|---|
| `PumpHall_ArchedBay` | (4k, 0, 0) for every bay |
| `PumpHall_EntranceGable` | (0, 0, 0) |
| `PumpHall_EndWall` | (length, 0, 0) |
| `PumpHall_FloorBay` | (0, 0, 0) and (length, 0, 0) turned by 180 degrees; the basins lie between |
| `PumpHall_WalkBay` | (4k, 0, 0) in the bays with a basin |
| `PumpHall_WeirBay` | (4k, 3.35, 0); other side (4k + 4, -3.35, 0) turned by 180 degrees |
| `PumpHall_PumpSet` | (4k + 2, 5.55, 0.35); other side turned by 180 degrees |
| `PumpHall_MainInlet` | (4k + 2, 5.10, 0.35); other side turned by 180 degrees |
| `PumpHall_PendantLamp` | (4k + 2, 0, 8.40) |

Water in the basins at z = -0.45, basin floor at -1.37; both belong to the level, as does any light. The hall needs a hole 1.45 m deep in the landscape between x = 4 and length - 4.

## Sizes
| Row | Household (V2) | Communal (V3) |
|---|---|---|
| 41 Drinking fountain | wall spout with shell basin | wash fountain, 6 m twin basin, arcade |
| 42 Hand pump | sink pump with lever on a stone sink | flywheel pump in a cast housing, two spouts |
| 43 Well | yard well with wooden lid | eight-sided well house, two wheels |
| 44 Water jar | two-stage filter jar | stone bench with four jars and taps |
| 45 Cistern | small vault in a yard | round drum with dome and outside stair to 3.8 m |
| 46 Water tank | header tank on four posts | riveted iron water tower |
| 47 to 49 Pipes | copper house pipe | 0.8 m main with bend, outfall and sluice valve |
| 50 Rain barrel | keg on a wall bracket | twin vats with trough |
| 51 Catchment trough | half log on forked posts | trestle channel, 3 m bays |
| 52 Wind rotor | cup rotor on a wall bracket | fan wheel on a frame |
| 53 Wind generator | mast with small propeller | stone tower mill with canvas sails |
| 54 Solar collector | glazed box with copper tank | row of trough mirrors |
| 55 Street lamp | timber garden lamp | iron standard with two arms, 4.6 m |
| 56 Wall lantern | caged bulkhead lamp | eight-sided lantern on a scrollwork arm |
| 57 Service cabinet | meter box | round iron switch house with copper dome |
| 58 Waste bin | willow basket on a post | sorting place with three bins |
| 59 Drain outlet | wall scupper with clay pipe | sluice wall with two gates and a path |
| 60 Water treatment | hut and open sand filter | pump hall |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0741_WallSpout_ShellBasin | primary | 0.6 x 0.33 x 1.54 | one-off | 5,554 | 2 | on the wall face (y = 0) at grade |
| ORRA-0742_SinkPump_StoneSink | primary | 0.93 x 0.53 x 1.21 | one-off | 4,158 | 2 | left rear corner at the wall (y = 0), z = 0 on the floor; front towards -Y |
| ORRA-0742_SinkPump_Lever | companion | 0.44 x 0.04 x 0.28 | one-off | 680 | 0 | hinge pin; grip towards +X, pump rod at x = -0.085 |
| ORRA-1241_WashFountain_TwinBasin6m | primary | 6.04 x 2.14 x 2.34 | 6 x 0 x 0 | 39,626 | 7 | start of the run at the front face of the wall (y = 0), z = 0 at grade; washing side on -Y |
| ORRA-1241_WashFountain_ArcadeBay | companion | 3.35 x 0.65 x 4.18 | 3 x 0 x 0 | 2,192 | 10 | centre line of the first pier (x = 0), front face at y = 0, z = 0 at grade; the arch springs to the next pier at x = 3 |
| ORRA-1241_WashFountain_ArcadeEnd | companion | 0.71 x 0.65 x 4.18 | one-off | 1,296 | 2 | centre line of the pier (x = 0), front face at y = 0, z = 0 at grade |
| ORRA-1242_FlywheelPump_CastHouse | primary | 1.69 x 1.46 x 2.3 | one-off | 4,774 | 5 | centre of the base, z = 0 at grade; wheel on +X, spouts on -Y and +Y |
| ORRA-1242_FlywheelPump_Wheel | companion | 0.29 x 1.14 x 1.14 | one-off | 2,224 | 1 | centre of the hub, shaft along X, handle towards +X |
| ORRA-0743_YardWell_CurbAndLid | primary | 2.12 x 2.13 x 2.34 | one-off | 8,680 | 9 | centre of the well, z = 0 on the paving round it |
| ORRA-1243_WellHouse_Octagon | primary | 5.48 x 5.48 x 6.82 | one-off | 93,446 | 21 | centre of the well, z = 0 at grade; open bays on all eight sides, wheels on -X and +X |
| ORRA-0744_FilterJar_TwoStage | primary | 0.47 x 0.59 x 1.47 | one-off | 11,330 | 2 | centre of the stand, z = 0 on the floor, tap towards -Y |
| ORRA-1244_JarBench_FourTaps | primary | 3.64 x 1.55 x 2.74 | one-off | 34,434 | 7 | left end of the bench, front of the slab at y = 0, z = 0 at grade; drinking side on -Y |
| ORRA-0745_CisternVault_Yard | primary | 2.58 x 2.04 x 1.74 | one-off | 18,618 | 2 | near end of the vault on its centre line, z = 0 at grade; runs along +X, tap towards -Y |
| ORRA-1245_CisternDrum_DomeStair | primary | 8.02 x 8.13 x 7.1 | one-off | 30,848 | 33 | centre of the drum, z = 0 at grade; stair begins on the -X side, main outlet at 58 degrees to the right of -Y |
| ORRA-0746_HeaderTank_FourPost | primary | 1.87 x 1.36 x 3.66 | one-off | 9,046 | 6 | centre between the posts, z = 0 at grade, tap towards -Y, ladder on +X |
| ORRA-1246_WaterTower_RivetedIron | primary | 5.9 x 5.15 x 13.07 | one-off | 54,300 | 44 | centre under the tank, z = 0 at grade; ladder on +X |
| ORRA-0750_RainKeg_WallBracket | primary | 0.85 x 0.78 x 1.51 | one-off | 7,412 | 3 | on the wall face (y = 0) at grade |
| ORRA-1250_RainVats_TwinTrough | primary | 3.6 x 1.88 x 2.79 | one-off | 15,242 | 4 | centre of the stand, z = 0 at grade, taps towards -Y |
| ORRA-0751_CatchTrough_ForkedPosts | primary | 2.89 x 0.62 x 2.13 | one-off | 12,804 | 4 | upper end of the trough on its axis, z = 0 at grade; runs along +X with 5.5 % fall |
| ORRA-1251_Flume_TrestleBay3m | primary | 3 x 1.43 x 3.13 | 3 x 0 x 0 | 3,728 | 3 | start of the bay on the centre line, z = 0 at grade; bottom of the channel at 2.54 m |
| ORRA-1251_Flume_SpoutEnd | companion | 1 x 0.99 x 3.11 | one-off | 1,690 | 3 | joint with the last bay on the centre line, z = 0 at grade; spout towards +X |
| ORRA-0759_WallScupper_ClayPipe | primary | 0.63 x 0.85 x 0.94 | one-off | 2,608 | 2 | on the wall face (y = 0) at grade; centre of the pipe at 0.62 m |
| ORRA-1259_SluiceOutfall_TwoGates | primary | 6.64 x 1.98 x 5.37 | one-off | 74,492 | 18 | centre of the front face, z = 0 on the sill of the openings; water flows towards -Y |
| ORRA-0752_CupRotor_WallBracket | primary | 0.18 x 0.53 x 0.86 | one-off | 2,030 | 1 | on the wall face (y = 0), lower edge of the wall plate |
| ORRA-0752_CupRotor_Cups | companion | 1.03 x 1.03 x 0.2 | one-off | 4,436 | 1 | centre of the hub on the shaft |
| ORRA-1252_FanRotor_GableFrame | primary | 1.41 x 1.41 x 2.49 | one-off | 3,264 | 4 | centre between the feet, on the roof platform or wall head |
| ORRA-1252_FanRotor_Head | companion | 0.25 x 2.45 x 0.94 | one-off | 1,352 | 2 | turning axis, on top of FanRotor_GableFrame |
| ORRA-1252_FanRotor_Wheel | companion | 2.62 x 0.15 x 2.6 | one-off | 3,408 | 1 | centre of the hub, shaft along Y, front towards -Y |
| ORRA-0753_MastGenerator_Yard | primary | 3.56 x 3.14 x 5.12 | one-off | 8,082 | 6 | foot of the mast, z = 0 at grade; switch box towards -Y |
| ORRA-0753_MastGenerator_Head | companion | 0.24 x 1.58 x 0.46 | one-off | 1,088 | 2 | turning axis on top of the mast |
| ORRA-0753_MastGenerator_Rotor | companion | 1.5 x 0.15 x 1.3 | one-off | 1,312 | 1 | centre of the hub, shaft along Y, front towards -Y |
| ORRA-1253_TowerMill_Stone | primary | 5.4 x 5.87 x 7.35 | one-off | 30,364 | 3 | centre of the tower, z = 0 at grade, door towards -Y |
| ORRA-1253_TowerMill_Cap | companion | 4.24 x 6.42 x 7.41 | one-off | 30,664 | 4 | centre on the rail; sails towards -Y |
| ORRA-1253_TowerMill_Sails | companion | 7.92 x 0.52 x 7.92 | one-off | 16,276 | 1 | centre of the hub at the end of the shaft, front towards -Y |
| ORRA-0754_SolarBox_BalconyTank | primary | 0.65 x 0.92 x 1.69 | one-off | 3,668 | 2 | between the rear posts, z = 0 on the balcony or terrace; the glass looks along +X |
| ORRA-1254_SolarTrough_MirrorRow | primary | 1.27 x 4.2 x 2.45 | 0 x 4.2 x 0 | 8,424 | 3 | start of the row under its axis, z = 0 at grade; the row runs along +Y, mirrors look along +X |
| ORRA-0755_GardenLamp_TimberPost | primary | 0.35 x 0.74 x 2.54 | one-off | 2,612 | 2 | foot of the post, z = 0 at grade; arm towards -Y |
| ORRA-1255_LampStandard_TwinArm | primary | 2 x 0.6 x 4.62 | one-off | 8,006 | 4 | foot of the standard, z = 0 at grade; arms along X |
| ORRA-0756_CageLamp_Bulkhead | primary | 0.17 x 0.26 x 0.68 | one-off | 3,510 | 1 | centre of the wall plate on the wall face (y = 0) |
| ORRA-1256_HoodedLantern_ScrollArm | primary | 0.48 x 1.25 x 1.14 | one-off | 4,825 | 3 | on the wall face (y = 0), 0.42 m under the arm |
| ORRA-0757_MeterBox_Wall | primary | 0.45 x 0.22 x 1.22 | one-off | 3,266 | 1 | centre of the box on the wall face (y = 0) |
| ORRA-1257_SwitchKiosk_RoundIron | primary | 1.76 x 1.76 x 3.37 | one-off | 7,424 | 3 | centre of the foot, z = 0 at grade, door towards -Y |
| ORRA-0758_PostBin_WillowBasket | primary | 0.38 x 0.55 x 1.26 | one-off | 15,442 | 3 | foot of the post, z = 0 at grade, basket towards -Y |
| ORRA-1258_SortingStation_ThreeBins | primary | 2.74 x 1.24 x 2.49 | one-off | 9,092 | 4 | left rear corner at the wall (y = 0), z = 0 at grade; front towards -Y |
| ORRA-0760_SandFilter_YardHut | primary | 3.41 x 1.56 x 2.26 | one-off | 18,374 | 2 | left rear corner of the hut at the boundary wall (y = 0), z = 0 at grade; front towards -Y |
| ORRA-1260_PumpHall_ArchedBay | primary | 4 x 13.22 x 9.06 | 4 x 0 x 0 | 44,262 | 14 | centre line of the hall at the rib that starts the bay, z = 0 on the floor |
| ORRA-1260_PumpHall_EntranceGable | companion | 1.95 x 13.13 x 8.67 | one-off | 59,960 | 9 | centre line of the hall at the first rib, z = 0 on the floor; outside is -X |
| ORRA-1260_PumpHall_EndWall | companion | 1.37 x 13.13 x 8.54 | one-off | 61,432 | 2 | centre line of the hall at the end of the last bay, z = 0 on the floor; outside is +X |
| ORRA-1260_PumpHall_WalkBay | companion | 4 x 2.31 x 2.66 | 4 x 0 x 0 | 20,334 | 5 | centre line of the walk at the start of the bay, z = 0 on the grating |
| ORRA-1260_PumpHall_WeirBay | companion | 4 x 2.89 x 3.05 | 4 x 0 x 0 | 18,932 | 7 | basin edge at the start of the bay (y = 0, basin towards -Y), z = 0 at the height of the grating walk |
| ORRA-1260_PumpHall_PumpSet | companion | 1.8 x 1.01 x 2.64 | one-off | 8,060 | 5 | centre of the plinth, z = 0 on the platform, dials towards -Y |
| ORRA-1260_PumpHall_MainInlet | companion | 1.57 x 1.7 x 1.62 | one-off | 11,062 | 5 | centre of the foot flange on the platform, back of the stone frame at y = +0.975 |
| ORRA-1260_PumpHall_FloorBay | companion | 4.04 x 12.16 x 2.71 | one-off | 18,916 | 11 | centre line of the hall at the gable (x = 0), z = 0 on the floor; basins begin at x = 4 |
| ORRA-1260_PumpHall_PendantLamp | companion | 0.61 x 0.61 x 1.92 | one-off | 3,588 | 1 | top of the rod at the ceiling |
| ORRA-0747_HousePipe_Straight1m | primary | 1 x 0.07 x 0.17 | 1 x 0 x 0 | 2,920 | 1 | start of the run on the wall face (y = 0), on the axis of the lower pipe |
| ORRA-0747_HousePipe_TapBranch | companion | 0.5 x 0.18 x 0.48 | 0.5 x 0 x 0 | 4,188 | 2 | start of the run on the wall face (y = 0), on the axis of the lower pipe |
| ORRA-0748_HousePipe_Elbow90 | primary | 0.3 x 0.07 x 0.3 | one-off | 2,252 | 1 | start on the wall face, axis of the lower pipe; travels along +X, leaves upwards |
| ORRA-0749_HousePipe_StopcockBox | primary | 0.55 x 0.45 x 0.4 | 0.44 x 0 x 0 | 2,000 | 1 | start of the run on the wall face (y = 0), on the axis of the lower pipe |
| ORRA-1247_MainPipe_Straight3m | primary | 3 x 1.04 x 1.04 | 3 x 0 x 0 | 4,064 | 1 | centre of the start flange face; the pipe runs along +X; axis 0.90 m above grade on MainPipe_Saddle |
| ORRA-1247_MainPipe_Saddle | companion | 0.71 x 1.25 x 1.4 | one-off | 762 | 2 | under the pipe axis, z = 0 at grade; the pipe runs along X at z = 0.90 |
| ORRA-1247_MainPipe_WallBracket | companion | 0.37 x 1.08 x 1.79 | one-off | 1,450 | 1 | on the pipe axis; wall face at y = +0.62, pipe along X |
| ORRA-1247_MainPipe_BlankCover | companion | 0.16 x 1.04 x 1.04 | one-off | 1,784 | 1 | centre of the sealing face, cover towards +X |
| ORRA-1248_MainPipe_Elbow90 | primary | 1.47 x 1.47 x 1.04 | one-off | 6,384 | 5 | centre of the start flange face, travel along +X, leaves towards +Y |
| ORRA-1248_MainPipe_Outfall | companion | 1.38 x 1.95 x 2.62 | one-off | 10,216 | 3 | wall face at y = 0, centre of the pipe where it leaves the wall; water side is -Y |
| ORRA-1249_MainPipe_SluiceValve | primary | 1.2 x 1.25 x 2.1 | 1.2 x 0 x 0 | 8,546 | 4 | centre of the start flange face, pipe along +X, wheel towards -Y |

### Notes per asset

* **ORRA-0741_WallSpout_ShellBasin**: Wall fountain for a house or a courtyard: shell-shaped half basin with rim at 0.89 m, brass tap with a wheel, cup on a chain, copper overflow down to the ground. The water in the bowl is its own slot.
* **ORRA-0742_SinkPump_StoneSink**: Household pump on a stone sink: small suction pump of green cast iron, drain, shelf with a pail. The lever SinkPump_Lever is a separate mesh on `lever`.
* **ORRA-0742_SinkPump_Lever**: Lever of SinkPump_StoneSink. One stroke turns it about Y by up to 40 degrees (grip up).
* **ORRA-1241_WashFountain_TwinBasin6m**: Public wash fountain, 6 m: two stone basins (rinse and wash) with a sloping washing edge at 0.74 m, copper main with four pairs of brass taps, riser with a red hand wheel, kerb to kneel on. Falling water, wash and baskets are placed in the level; the taps are listed as connection points.
* **ORRA-1241_WashFountain_ArcadeBay**: Arcade in front of the wash fountain: pier and round arch, 3 m, 2.48 m clear, 3.4 m clear height. Two bays and WashFountain_ArcadeEnd belong to one fountain; set them 2.05 m in front of its wall.
* **ORRA-1241_WashFountain_ArcadeEnd**: Last pier for WashFountain_ArcadeBay; closes a row on its right-hand side.
* **ORRA-1242_FlywheelPump_CastHouse**: Public pump of green cast iron, 2.27 m to the tip, two spouts at 0.8 m with grates for buckets, copper cap. FlywheelPump_Wheel goes on `flywheel` and turns about X.
* **ORRA-1242_FlywheelPump_Wheel**: Flywheel with a hand grip, 1.14 m. Turn it about X.
* **ORRA-0743_YardWell_CurbAndLid**: Household well: square stone curb with a board lid in two leaves (one closed, one standing open), iron bow with sheave, rope and pail. The water stands 0.32 m above the ground inside the curb, so the terrain needs no hole.
* **ORRA-1243_WellHouse_Octagon**: Public well under an eight-sided iron pavilion, 5.9 m across the steps and 6.7 m to the tip: cast columns with ring brackets, green copper roof, stone curb with two pails on one shaft (one goes up while the other goes down). Two steps of 0.15 m; a person walks in under 2.62 m.
* **ORRA-0744_FilterJar_TwoStage**: Household water filter: porous clay jar with lid on top, glazed jar with a brass tap below, 1.42 m high. Water seeps from the upper into the lower jar. Two ceramic materials.
* **ORRA-1244_JarBench_FourTaps**: Drinking place with four filter jars for a market or a square: stone bench, brass taps at 0.5 m, stone trough for the drips, cups on pegs, small tiled roof. 3.2 m wide.
* **ORRA-0745_CisternVault_Yard**: Household cistern under a stone barrel vault, about 2.5 m3: boarded inspection door in the end wall, draw-off tap over a basin, overflow and vent of copper. Not enterable, the door is fixed.
* **ORRA-1245_CisternDrum_DomeStair**: Public cistern of dressed stone, 7 m across, 3.8 m to the rim and 6.9 m to the tip, green copper dome. An outside stair of 26 steps with pipe railing leads to a landing with a hatch (closed). Water gauge with float weight, flanged outlet for the big main at 0.90 m. Not enterable.
* **ORRA-0746_HeaderTank_FourPost**: Header tank of a house: plank box for about 1 m3 on four posts, underside at 2.4 m, held together by iron rods, copper drop pipe with a tap, fixed ladder. Loose lid in two parts.
* **ORRA-1246_WaterTower_RivetedIron**: Town water tower of riveted iron, 12.8 m to the tip, about 35 m3: four battered legs with rod bracing, round tank with a dished bottom, gallery at 7.5 m, caged ladder, green copper roof. A person walks between the legs.
* **ORRA-0750_RainKeg_WallBracket**: Rain keg lying on two wall brackets, about 110 litres, strainer funnel at 1.55 m under a downpipe, tap at 0.8 m, overflow to the ground.
* **ORRA-1250_RainVats_TwinTrough**: Two rain vats for a row of houses, together about 5000 litres, on stone and oak bearers; both are filled from one copper trough and joined by a pipe with a stop valve. Large brass taps at 0.55 m.
* **ORRA-0751_CatchTrough_ForkedPosts**: Hollowed half log on two forked posts; it carries water from a roof edge at 2.0 m to a tub. A chain leads the water down without splashing.
* **ORRA-1251_Flume_TrestleBay3m**: Raised water flume, 3 m bay with one trestle, 1.9 m clear under the caps for a path. Bays butt at x = 0 and 3; on falling ground lower the module and sink the feet by up to 0.15 m. Water is its own slot and flows towards +X.
* **ORRA-1251_Flume_SpoutEnd**: Open end of the flume with a copper lip. The falling water is an effect in the level.
* **ORRA-0759_WallScupper_ClayPipe**: Drain mouth in a garden wall: clay pipe in a stone frame, splash stones below. Damp streaks belong to the wall and are placed as a decal.
* **ORRA-1259_SluiceOutfall_TwoGates**: Outlet of a town drain or mill channel: stone wall 6.6 m wide with two openings of 1.5 x 1.5 m, plank gates in iron guides, lifted by screw spindles with red hand wheels (left gate nearly shut, right gate open). A path with pipe railings runs over it at 2.51 m, 1.24 m clear, 1.0 m beside the hand wheels. Put water and bed in the level: sill at z = 0, footing down to -0.35 m.
* **ORRA-0752_CupRotor_WallBracket**: Wall bracket of a small wind drive with an upright shaft; a shaft through the wall turns a pump, a fan or a sharpening stone inside. Put CupRotor_Cups on `rotor`.
* **ORRA-0752_CupRotor_Cups**: Four copper cups, 1.07 m across. Turns about Z, seen from above counter-clockwise; about 60 turns a minute in a fresh wind.
* **ORRA-1252_FanRotor_GableFrame**: Iron trestle for the town fan rotor, footprint 1.4 x 1.4 m, for the ridge platform of a hall or a flat wall head. FanRotor_Head turns about Z on `head`; its wheel is FanRotor_Wheel.
* **ORRA-1252_FanRotor_Head**: Gear head with tail vane; the wheel looks into the wind (-Y). Turns about Z.
* **ORRA-1252_FanRotor_Wheel**: Fan wheel of eighteen thin blades of painted board, 2.6 m across. Turns about Y, 20 to 40 turns a minute.
* **ORRA-0753_MastGenerator_Yard**: Guyed timber mast for one house, 5 m, three stays to stone anchors on a circle of 1.75 m, climbing pegs from 1.55 m, switch box with two dials. MastGenerator_Head and _Rotor are separate moving parts.
* **ORRA-0753_MastGenerator_Head**: Small generator in a copper case with a tail vane. Turns about Z into the wind.
* **ORRA-0753_MastGenerator_Rotor**: Three carved ash blades, 1.72 m across. Turns about Y, 150 to 250 turns a minute.
* **ORRA-1253_TowerMill_Stone**: Stone tower of a wind works that lifts water or drives saws, 7.0 m to the curb, 5.3 m across at the foot. Door and windows are closed and fixed. TowerMill_Cap turns about Z on the iron rail, TowerMill_Sails turn on its shaft.
* **ORRA-1253_TowerMill_Cap**: Cap of the tower mill, sheathed in copper that has gone green. A chain wheel at the back turns it into the wind; the chains end 4.2 m below and can be extended by the level artist. Turns about Z.
* **ORRA-1253_TowerMill_Sails**: Four lattice sails with canvas, 8.3 m across. The collision hull is a full disc so that nobody walks into the circle; drop it when the sails hang high. Tilt it 5 degrees back to follow the shaft of the cap. Turns about the shaft, 8 to 14 turns a minute.
* **ORRA-0754_SolarBox_BalconyTank**: Small sun boiler for a balcony: copper coil behind glass, 60 litre copper tank above it, water circulates by itself. The sun of Bellmouth stands on the horizon, so the box is almost upright: turn +X to the sun.
* **ORRA-1254_SolarTrough_MirrorRow**: Mirror trough for a public sun boiler, 4.2 m modules in a row along Y. It throws the light on a copper pipe in the focal line; hand wheel with worm gear sets the tilt. Turn +X to the sun and keep rows 6 m apart: the sun stands only a few degrees high.
* **ORRA-0755_GardenLamp_TimberPost**: Garden lamp: oak post with a hanging lantern under a green hood, lamp at 1.86 m. The glowing slot marks the light; put a warm point light (about 2200 K, 150 lm) at `light`.
* **ORRA-1255_LampStandard_TwinArm**: Two-armed street lamp of green cast iron, 4.57 m: fluted shaft on a stone foot, scrollwork arms, eight-sided lanterns with their underside at 2.97 m. Put warm lights at `light 1` and `light 2` (about 2200 K, 600 lm).
* **ORRA-0756_CageLamp_Bulkhead**: Caged wall lamp for cellars, quays, bridges and engine rooms: thick glass, brass cage, copper feed pipe. Fix the pivot at 2.3 m. Put a small warm light at `light` (about 2400 K, 250 lm).
* **ORRA-1256_HoodedLantern_ScrollArm**: Large street lantern on a scrollwork arm of near-black forged iron, 1.1 m reach, lantern 0.8 m high. Fix the pivot at 3.6 m; the lantern then hangs 3.1 m above the street. Put a warm light at `light` (about 2200 K, 700 lm).
* **ORRA-0757_MeterBox_Wall**: Meter box of a house: small cast door with a window over two dials, copper lid, three pipes to the ground. Fix the pivot at 1.5 m; the pipes then end 0.6 m above the ground, HousePipe_Straight1m continues them.
* **ORRA-1257_SwitchKiosk_RoundIron**: Round switch house of riveted iron for the lamps and pumps of a quarter, 1.76 m across the foot, 3.27 m high, copper dome. The curved door is closed and fixed; the red zigzag on it is the warning sign for current (our own drawing).
* **ORRA-0758_PostBin_WillowBasket**: Litter basket for a lane or a garden: willow basket in two iron hoops on an oak post. The basket lifts out in reality; here it is one mesh.
* **ORRA-1258_SortingStation_ThreeBins**: Sorting place of a quarter with three lidded bins: leaves and kitchen scraps, broken pots, bricks and rubble. Each has its own colour and a picture sign (our own drawings), copper roof. Lids are closed and fixed. 2.44 m wide.
* **ORRA-0760_SandFilter_YardHut**: Water filter of one household: tool and pump hut with a slate lean-to roof, 1.7 x 1.25 m, beside it an open bed of sand and gravel, sprinkler pipes and a tap for the clean water. The hut is closed and has no inside.
* **ORRA-1260_PumpHall_ArchedBay**: One bay of the town pump hall: riveted green iron rib of 12.6 m span, 8.3 m high, glass vault on a stone plinth, copper mains along both walls, ridge ventilator. Bays butt at x = 0 and 4, each carries half of the rib on both ends; the last one is closed by PumpHall_EndWall. No floor: see PumpHall_WalkBay and PumpHall_WeirBay.
* **ORRA-1260_PumpHall_EntranceGable**: Entrance gable of the pump hall: plinth, iron glazing bars, double door of 2.5 x 2.7 m standing open, small copper canopy. The glass is one sheet behind the bars.
* **ORRA-1260_PumpHall_EndWall**: End wall of the pump hall with the closing rib; the large window looks out over the harbour. The glass is one sheet behind the bars.
* **ORRA-1260_PumpHall_WalkBay**: Middle walk of the pump hall, 4 m: iron grating 1.6 m wide between stone kerbs with pipe railings and ball joints; walls go down to -1.37 m into the basin. Water at -0.45 m belongs to the level.
* **ORRA-1260_PumpHall_WeirBay**: Side of the basin with a weir, 4 m: stone wall, iron crest over which the water runs in a sheet, channel, gate post with screw spindle and wheel, platform at 0.35 m with a pipe railing. In the hall set it at y = +3.35, on the other side turned by 180 degrees. The falling water is modelled, slot `M_BM_FallingWater`; hide it if you use an effect.
* **ORRA-1260_PumpHall_PumpSet**: Pump of the town water works on a stone plinth, 2.6 m high: blue-green cast case, brass cylinder and rocker, two dials without figures, copper by-pass with a red wheel. The suction flange is 0.52 m across the pipe; the big main meets it through a wall or with a reducer in the level. No animation: one mesh.
* **ORRA-1260_PumpHall_MainInlet**: Inlet of the big main into the basin of the pump hall: segmented blue-green bend of 0.8 m pipe that drops through the platform, stone frame at the wall, dial and red bleed wheel. It closes the platform for walking; put it at the far end or between two stairs.
* **ORRA-1260_PumpHall_FloorBay**: Floor of the first and last bay of the pump hall: stone slabs from wall to wall, end walls of both basins with kerb and railing, two steps up to each platform. Turn it by 180 degrees for the far end.
* **ORRA-1260_PumpHall_PendantLamp**: Hanging lamp of the pump hall: green shade with cream inside, caged glass, 1.45 m rod (scale only the rod by using a longer copy, not the whole lamp). In the hall it hangs on `lamp` of each bay. Put a warm light at `light` (about 2500 K, 1200 lm).
* **ORRA-0747_HousePipe_Straight1m**: Cold and warm water for a house: 35 mm and 25 mm copper side by side on an oak batten with brass clips, 1 m.
* **ORRA-0747_HousePipe_TapBranch**: Tap branch for HousePipe_Straight1m, 0.5 m of the run. Mouth 0.26 m below the lower pipe.
* **ORRA-0748_HousePipe_Elbow90**: Bend for HousePipe_Straight1m in the wall plane. The lower pipe leaves at x = 0.26, z = 0.26; for the next straight turn it by -90 degrees about Y (Blender), so that the lower pipe stays outside.
* **ORRA-0749_HousePipe_StopcockBox**: Little wall box with the two stopcocks of a house, door open. Takes 0.44 m of the HousePipe run.
* **ORRA-1247_MainPipe_Straight3m**: Cast main, 0.80 m thick, 3 m between the flange faces, sixteen bolts per flange. Faces meet exactly; bolt holes line up when the pieces are not rolled about X. Two saddles or wall brackets carry one length.
* **ORRA-1247_MainPipe_Saddle**: Two-part stone saddle with an iron strap for the main. About 0.6 m from each flange is a good place.
* **ORRA-1247_MainPipe_WallBracket**: Wall bracket for the main, for example along a quay or under a bridge arch. One every 1.5 m.
* **ORRA-1247_MainPipe_BlankCover**: Blank cover that closes an open end of the main.
* **ORRA-1248_MainPipe_Elbow90**: Quarter bend for the main, built from five short rings with raised seams, radius 0.80 m. Ends at (0.95, 0.95). Turn it about X for risers and drops.
* **ORRA-1248_MainPipe_Outfall**: Outfall bend for a quay or pump-hall wall: comes out of a stone block, turns down and ends 1.75 m lower. Put the mouth above the water and add the falling water in the level. Weed at the lip needs a two-sided material.
* **ORRA-1249_MainPipe_SluiceValve**: Sluice valve for the main, 1.2 m long: flat gate housing with a bolted bonnet, bevel gear, red hand wheel 1.9 m above grade at the axis and pressure gauge. The wheel is part of the mesh.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_FallingWater | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_MirrorSilvered | 1.0 | 512 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_Ochre | 1.0 | 1024 px | 0.36 x 0.235 x 0.085, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaintedTimber_SignalRed | 1.0 | 1024 px | 0.36 x 0.055 x 0.04, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 59 passed clean, 6 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0743_YardWell_CurbAndLid: texel_density: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies
* ORRA-1243_WellHouse_Octagon: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-0750_RainKeg_WallBracket: pivot: origin is 0.040 m outside the bounds
* ORRA-0751_CatchTrough_ForkedPosts: texel_density: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies
* ORRA-0753_MastGenerator_Rotor: uv_area: 15 of 1312 triangles (1.14%) have no UV area
* ORRA-0753_MastGenerator_Rotor: ucx_size: UCX_ORRA-0753_MastGenerator_Rotor_00 sticks out 0.419 m past the render mesh
* ORRA-0760_SandFilter_YardHut: duplicate_faces: 36 triangles duplicate another one in the same place

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_HallGlass` (pump hall), `M_BM_WindowGlass` (meter dials, solar box, small windows), `M_BM_HarborGlass` (lamps): no textures, need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
  In the concept picture the hall glass has streaks of condensation; a vertical normal map in that material gives the look.
* `M_BM_LampGlow` is emissive and has no texture. Drive it with a parameter so that lamps can be switched. The `light` connection in the manifest says where the light belongs.
* `M_BM_FallingWater` (weirs of the pump hall): opaque streaks. Pan the texture along V, or hide the section and use a water effect.
* `M_BM_WaterFilm` (water in troughs, basins and wells) is a flat stand-in; swap it for the project's water.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; plain walls, paving, water in the basins, ground and lamp light are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** the well house 1243, the stair and dome of the cistern 1245, the platform of the sluice 1259 and two bays of the pump hall 1260 were checked with the walk checker of Tool Q against the finished
  files, once on the collision hulls and once on the visible mesh: 5 of 5 pass. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds every piece facing outward (`validation/orientation_report.json`).
* **Files:** every FBX was imported again into an empty Blender scene. Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **All moving things are static.** Rotors, sails, wheels and the pump lever are separate meshes with usable pivots, but there is no animation. Hand wheels on valves and weirs are part of their mesh.
* **Triangle counts:** the pump-hall parts are heavy for what they are (end wall 65,000, gable 54,000, bay 44,000) because every glazing bar and rivet is a mesh. They count on Nanite, and they carry glass, so they need the
  split described above. A far proxy should be a plain arch with a masked texture.
* **Thin bars** (glazing, scrollwork, grating) may shimmer in the distance.
* **Pump hall platforms** are 0.77 m clear beside a pump and closed where a `MainInlet` stands.
* **Loads and flow are rules of thumb.** Proportions were checked for plausibility, nothing was calculated.
* The symbols on switch house and bins are simple drawings of our own (zigzag, leaf, jar, bricks). Change them if the project has its own signs.
* Ladders on `0746` and `1246` need a ladder volume or climbing logic.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0743_YardWell_CurbAndLid`, `1243_WellHouse_Octagon`, `0750_RainKeg_WallBracket`, `1250_RainVats_TwinTrough`, `0751_CatchTrough_ForkedPosts`: pails, kegs and vats are made of staves, and one could look through the joints between them; on the small pails the inside wall also came out through the outside near the bottom. The joints are now grooves that close at the inside, and the inside follows the taper of the outside. Size, place and names are the same.
* `1260_PumpHall_MainInlet`: round the foot of the pipe one could see into the back of its flange through a ring-shaped gap. A collar closes it.
* `1260_PumpHall_WeirBay`: the gate post with screw and hand wheel at the start of the bay was cut in half and had no other half in the bay before; the railing had a gap of 10 cm at every joint. Each bay now carries whole posts and the railing runs through. `1260_PumpHall_WalkBay`: the railing posts at both ends are whole. The gate posts end in the coping and no longer show through the wall below it. At the open ends of both bays the cut faces no longer cover each other in one plane, and all cut parts are closed. `1242_FlywheelPump_CastHouse`: gap behind the ring closed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1257_SwitchKiosk_RoundIron`: the grain of the two small arrows on the badge runs along them. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the thin pipes of `0748_HousePipe_Elbow90` and `0749_HousePipe_StopcockBox` lie in their clips, the scrolls of `0752_CupRotor_WallBracket` meet the wall plate and each other, the copper cap of `0755_GardenLamp_TimberPost` sits on the post, the shaft flange of `1242_FlywheelPump_CastHouse` on the housing, the bucket of `1243_WellHouse_Octagon` hangs from the windlass, the lifting eye of `1247_MainPipe_BlankCover` and the gauges of `1249_MainPipe_SluiceValve` and `1260_PumpHall_MainInlet` (52 mm) sit on their pipe, the spreaders of `1251_Flume_TrestleBay3m` on the side boards, the scrolls of `1255_LampStandard_TwinArm` on the stay (31 mm), the dome of `1257_SwitchKiosk_RoundIron` on the wall, pipes and irons of `1260_PumpHall_ArchedBay` and `1260_PumpHall_PumpSet` on their supports, the bulbs of `0756_CageLamp_Bulkhead` and `1260_PumpHall_PendantLamp` in a brass socket, the scrolls of `1256_HoodedLantern_ScrollArm` on arm and wall bar (37 mm), the weed of `1248_MainPipe_Outfall` on its rim and the weed on `1259_SluiceOutfall_TwoGates` on the gate (13 to 61 mm in front of it). The posts and braces of `1258_SortingStation_ThreeBins` carry the roof now (they ended 5 cm below it). The strap of the pipe saddles ends on its feet, and the vent cap of the lanterns `1255` and `1256_HoodedLantern_ScrollArm` sits on their roof. The cage of the pendant lamp reaches its shade. In `1248_MainPipe_Outfall` an open ring of 3 cm between the straight barrel and the bend let one look into the pipe; there and in `1248_MainPipe_Elbow90` the barrel reaches into the bend now and a weld bead covers the joint. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `1260_PumpHall_PumpSet` 13 mm shorter, `1247_MainPipe_BlankCover` 15 mm shorter.
