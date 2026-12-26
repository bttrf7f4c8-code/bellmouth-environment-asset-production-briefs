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
