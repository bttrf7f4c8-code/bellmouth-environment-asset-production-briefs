# Batch_070 - Landmarks of the concept pictures

25 meshes for four places that the concept pictures show and the catalogue does not have: the **horned clock tower**, the **iron arch bridge** between two stone towers, the **open shipyard hall** and the **airfield** with hangar, runway and windsock.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row that lies closest to it: `1280` (street clock), `1116` (bridge), `1094` (boathouse), `1412` (platform module), `1246` (tank).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**. The pieces of a building share one centre line, so every joint is a plain offset.

## 1. Clock tower (`1280`), 35.6 m with three middle storeys
Stack the pieces on the same centre, yaw 0:

| Piece | z of its origin | Remark |
|---|---:|---|
| `ClockTower_Base` | 0 | gate on -Y with closed door leaves |
| `ClockTower_Shaft46` | 5.96, then +4.60 each | one to four of them; the tower in the test has three |
| `ClockTower_ClockStorey` | on top of the last shaft | four dials |
| `ClockTower_HornCrown` | clock storey + 5.64 | two bent horns of green copper sheet, bell beam |
| `ClockTower_Bell` | crown + 4.54 | swings round local X |
| `ClockTower_HandHour`, `HandMinute` | clock storey + 2.60, 3.56 m out on each side | turn round local Y; both point to the top mark at 0 degrees |

* The hands are separate, so the time can be set or driven. The dials have twelve strokes and no figures. **Whether Orra divides its day into twelve is for you to decide**; the strokes are part of the clock storey.
* The tower is closed: no stairs, no inside.

## 2. Iron arch bridge (`1116`), 24 m clear span
* Road level is z = 0 for all bridge pieces. It lies **8 m above the quay** (quay = -8.0, mean water = -9.6).
* `ArchBridge_Span24`: origin in the middle, ends at x = -12 and +12. Riveted arch ribs, plank road 4 m wide, a raised plank footway of 0.8 m on each side, railing, lamps.
* `ArchBridge_TowerHead` stands above the road, `ArchBridge_TowerFoot` below it, on the same origin. Their centre lies 2.5 m behind the end of the span. The right side uses the same meshes turned by 180 degrees.
* `ArchBridge_LandArch8m`: stone approach, 8 m per piece, as many as needed. Its foot stands on the harbour bed; weed and barnacles sit between high and low water.

## 3. Shipyard hall (`1094`), 24 m wide, 17 m high
* `YardHall_Bay6`: 6 m of hall with its front frame. Put as many behind each other along +Y as the ship is long. `YardHall_Portal` closes the open front, `YardHall_GlassGable` the back.
* The front stays open: a hull 21 m long and 6 m wide with scaffolding fits into four bays. The timber hull itself comes with Batch_071.
* Lamp point: 14.48 m above the floor in the middle of a bay.

## 4. Airfield (`1412`, `1246`)
* **Hangar:** `Hangar_Front`, then `Hangar_Bay5` (5 m each) along +Y, then `Hangar_Back`. Four `Hangar_DoorLeaf` hang on the rail at the points `door leaf 1` to `4`, two on each track; slide them along local X. Fully open the doorway is about 4.4 m wide with the leaves on the front, or 8.7 m with the leaves taken off.
* **Runway:** slabs of 5 x 5 m, surface at z = 0, origin in the middle of the edge x = 0. `SlabThreshold` carries the white bars, `SlabEdgeLine` one white line on its -Y side, `SlabCracked` a broken corner. **No numbers and no letters** are painted.
* **Windsock:** `Windsock_Sock` hangs on the point `sock` of the mast, 6.90 m up. It turns round local Z; the cloth points to +X. It is static, a cloth simulation or a slow turn has to be added.
* `Hangar_CopperTank` stands beside the hangar as in the concept picture. What it holds is open: the mesh carries no sign.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1280_ClockTower_Base | companion | 8.1 x 9.21 x 6.37 | one-off | 64,356 | 8 | centre of the tower, z = 0 at the sill of the gate |
| ORRA-1280_ClockTower_Shaft46 | companion | 7.35 x 7.35 x 4.6 | 0 x 0 x 4.6 | 40,912 | 1 | centre of the tower, z = 0 at the foot of the storey |
| ORRA-1280_ClockTower_ClockStorey | companion | 8.05 x 8.06 x 5.65 | one-off | 60,772 | 2 | centre of the tower, z = 0 at the foot of the storey |
| ORRA-1280_ClockTower_HornCrown | companion | 6.88 x 6.89 x 10.2 | one-off | 47,136 | 14 | centre of the tower, z = 0 on the cornice of the clock storey |
| ORRA-1280_ClockTower_Bell | companion | 1.68 x 1.6 x 1.9 | one-off | 7,204 | 2 | axle of the bell; it swings round local X |
| ORRA-1280_ClockTower_HandHour | companion | 0.25 x 0.07 x 1.18 | one-off | 240 | 0 | axle of the hands on the dial; points to the top mark, turns round local Y |
| ORRA-1280_ClockTower_HandMinute | companion | 0.17 x 0.1 x 1.64 | one-off | 240 | 0 | axle of the hands on the dial; points to the top mark, turns round local Y |
| ORRA-1116_ArchBridge_Span24 | companion | 24.07 x 6.37 x 10.27 | one-off | 127,034 | 39 | middle of the bridge, z = 0 at road level |
| ORRA-1116_ArchBridge_TowerHead | companion | 5.53 x 9.55 x 11.61 | one-off | 103,834 | 18 | centre of the tower, z = 0 at road level |
| ORRA-1116_ArchBridge_TowerFoot | companion | 6.2 x 9.35 x 12.4 | one-off | 134,048 | 5 | centre of the tower, z = 0 at road level, 8 m above the quay |
| ORRA-1116_ArchBridge_LandArch8m | companion | 8 x 7.45 x 13.39 | 8 x 0 x 0 | 116,604 | 17 | start of the bay on the centre line of the road, z = 0 at road level |
| ORRA-1094_YardHall_Bay6 | companion | 25.81 x 6 x 18.68 | 0 x 6 x 0 | 66,586 | 28 | centre line of the hall at the front of the bay, z = 0 on the quay |
| ORRA-1094_YardHall_Portal | companion | 25.91 x 1.42 x 17.73 | one-off | 42,470 | 20 | centre line of the hall in the plane of the first bay, z = 0 on the quay |
| ORRA-1094_YardHall_GlassGable | companion | 25.58 x 0.47 x 17.19 | one-off | 56,506 | 10 | centre line of the hall in the plane where the last bay ends, z = 0 on the quay |
| ORRA-1412_Hangar_Bay5 | companion | 14.95 x 5.01 x 7.69 | one-off | 67,980 | 22 | centre line of the hangar at the front of the bay, z = 0 on the floor |
| ORRA-1412_Hangar_Front | companion | 15.8 x 1.34 x 7.69 | one-off | 19,398 | 14 | centre line of the hangar in the plane where the first bay starts, z = 0 on the floor |
| ORRA-1412_Hangar_DoorLeaf | companion | 2.24 x 0.16 x 4.66 | one-off | 3,448 | 1 | middle of the running rail; slides along local X |
| ORRA-1412_Hangar_Back | companion | 14.89 x 0.63 x 7.69 | one-off | 26,296 | 10 | centre line of the hangar in the plane where the last bay ends, z = 0 on the floor |
| ORRA-1412_Windsock_Mast | companion | 5.68 x 4.93 x 7.58 | one-off | 2,934 | 5 | foot of the mast on the ground |
| ORRA-1412_Windsock_Sock | companion | 3.4 x 0.62 x 0.97 | one-off | 7,576 | 0 | axle on the mast; turns round local Z, the cloth points to +X |
| ORRA-1412_Runway_SlabPlain | companion | 5 x 5 x 0.31 | 5 x 5 x 0 | 470 | 1 | middle of the edge x = 0, z = 0 on the surface |
| ORRA-1412_Runway_SlabEdgeLine | companion | 5 x 5 x 0.31 | 5 x 0 x 0 | 1,184 | 1 | middle of the edge x = 0, z = 0 on the surface |
| ORRA-1412_Runway_SlabThreshold | companion | 5 x 5 x 0.31 | 0 x 5 x 0 | 7,334 | 1 | middle of the edge x = 0, z = 0 on the surface |
| ORRA-1412_Runway_SlabCracked | companion | 5.06 x 5.06 x 0.36 | 5 x 5 x 0 | 2,574 | 1 | middle of the edge x = 0, z = 0 on the surface |
| ORRA-1246_Hangar_CopperTank | companion | 1.91 x 1.85 x 4.97 | one-off | 15,734 | 3 | centre of the tank on the ground |

### Notes per asset

* **ORRA-1280_ClockTower_Base**: Foot of the horned clock tower, 7.2 m square on a plinth of 8.04 m, with a closed two-leaf gate under a round arch, two hanging lamps and slit lights on the other three sides. The tower cannot be entered.
* **ORRA-1280_ClockTower_Shaft46**: Storey of the tower shaft, 4.6 m high. Stack one, two or three between base and clock storey; turn every second one by 90 degrees so that the stones do not repeat.
* **ORRA-1280_ClockTower_ClockStorey**: Clock storey with a dial of 2.84 m on each side: dark plate, raised brass marks, twelve parts. The hands are separate meshes (ClockTower_HandHour and ClockTower_HandMinute) that sit on the points hands 1 to 4.
* **ORRA-1280_ClockTower_HornCrown**: Top of the horned clock tower: stepped footing, two curved horns of copper sheet, 8.7 m high and sharp towards the tip, and the iron beam that carries the bell. The large sister of ORRA-1280 HornClock.
* **ORRA-1280_ClockTower_Bell**: Bronze-coloured bell of the clock tower, 1.60 m wide, with timber yoke and clapper. Swings round local X, up to 35 degrees to each side without touching horns or beam.
* **ORRA-1280_ClockTower_HandHour**: Hand of the tower clock. To the right as seen from outside is a positive turn; at the real pace of the game's day or stopped, as the story needs.
* **ORRA-1280_ClockTower_HandMinute**: Hand of the tower clock. To the right as seen from outside is a positive turn; at the real pace of the game's day or stopped, as the story needs.
* **ORRA-1116_ArchBridge_Span24**: Iron arch of 24 m between the faces of two ArchBridge_TowerFoot pieces: three riveted ribs, crossed ties, timber road 4 m wide with iron wheel strips, raised footways, ring railing and four lanterns. Road 8 m above the quay; under the crown there is a clear height of 7.3 m above high water.
* **ORRA-1116_ArchBridge_TowerHead**: Upper part of the bridge tower: a passage 6.2 m wide for the road and both footways, vaulted over, with lanterns, a window on each side and a flat lead-drained top. The top cannot be reached.
* **ORRA-1116_ArchBridge_TowerFoot**: Lower part of the bridge tower, from the sea bed (12.4 m below the road) to the road, with weed and tide marks for a quay 8 m below the road, three springing stones for the iron ribs on +X, mooring rings and iron rungs. For the other bank turn it by 180 degrees.
* **ORRA-1116_ArchBridge_LandArch8m**: Stone bay that carries the road from the bridge tower to the bank: arch of 6.1 m, road of setts, flagged footways and parapets. Bays butt at x = 0 and 8, each brings half a pier. The foot reaches 12.4 m below the road; on rising ground it simply disappears in the slope.
* **ORRA-1094_YardHall_Bay6**: One bay of the open shipyard hall: riveted lattice arch of 24 m span in the middle of the bay, 16.4 m to the crown, glass vault on a low wall, corrugated iron along the lower wall, ridge ventilator. Bays butt every 6 m along Y, as many as the ship needs. Clear width 22.5 m between the feet, clear height 15.9 m.
* **ORRA-1094_YardHall_Portal**: Open front of the shipyard hall: heavy lattice arch, inner arch with rods and rings, round brass boss at the crown. Goes in front of the first YardHall_Bay6 at the same position. Clear opening 21 m wide and 14 m high.
* **ORRA-1094_YardHall_GlassGable**: Closed glass end wall of the shipyard hall. Goes behind the last YardHall_Bay6; its outer side looks towards +Y.
* **ORRA-1412_Hangar_Bay5**: Bay of the airfield hangar: riveted arch of 14 m span in the middle, 7.2 m to the crown, green corrugated iron with two strips of ribbed glass. Bays butt every 5 m along Y. No floor: use Runway_Slab pieces or packed ground.
* **ORRA-1412_Hangar_Front**: Front of the airfield hangar with an opening of 8.8 x 4.45 m, two running rails under a rain hood and two lamps. Four Hangar_DoorLeaf pieces hang on the rails: the inner two on the back rail, the outer two on the front rail, so that they slide past each other.
* **ORRA-1412_Hangar_DoorLeaf**: Sliding leaf of the hangar door, 2.24 x 4.47 m, hung on two grooved rollers. Slide it along local X.
* **ORRA-1412_Hangar_Back**: Back of the airfield hangar with a closed boarded door and three many-paned windows. Its outer side looks towards +Y.
* **ORRA-1412_Windsock_Mast**: Mast of the airfield windsock, 7.2 m, with climbing irons and three stays. The sock is a separate mesh that turns on the head of the mast.
* **ORRA-1412_Windsock_Sock**: Orange and white windsock in a fresh wind, 2.7 m long. Turn it round Z with the wind; for gusts let it swing a few degrees. No cloth simulation in it.
* **ORRA-1412_Runway_SlabPlain**: Four concrete slabs of 2.5 m, together 5 x 5 m. Runway: three of them side by side make 15 m. Also the apron and the hangar floor.
* **ORRA-1412_Runway_SlabEdgeLine**: Edge piece of the runway: worn white line 0.30 m from the edge on -Y. For the other edge turn it by 180 degrees.
* **ORRA-1412_Runway_SlabThreshold**: Threshold of the runway: three worn white bars of 0.9 x 4 m. Three pieces side by side give the row of nine bars at the end of the runway.
* **ORRA-1412_Runway_SlabCracked**: Slabs with settled broken corners and grass in the joints. The highest step is 12 mm, wheels and feet pass without trouble.
* **ORRA-1246_Hangar_CopperTank**: Copper vessel on an iron stand beside the hangar, with sight glass, gauge, valve, hose and a swan neck that ends in a flange for the hangar wall. What it holds is not said: that is a matter for the story.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_SignalRed | 1.0 | 1024 px | 0.36 x 0.055 x 0.04, painted area only (ORM blue) |
| M_BM_RunwayConcrete | 2.0 | 1024 px |  |
| M_BM_RunwayPaint | 1.0 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_SignalOrange | 1.0 | 1024 px | 0.9 x 0.3 x 0.075, everywhere |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 25 passed clean, 0 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.


## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* Glass: `M_BM_HallGlass`, `M_BM_HarborGlass` are **translucent**, listed under `materials` in the manifest. The panes of the hall and the hangar are thin closed boxes.
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons).

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the four landmarks put together on their connection points. Water, grass, ground and banks are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** all four places were put together on their connection points. Bridge: 8 pieces, 7 joints. Tower: 7 pieces, 6 joints. Shipyard hall: 6 pieces, 5 joints. Airfield: 51 pieces, 4 joints at the hangar. Widest gap 0.00 mm.
* **Overlaps:** every pair of collision bodies was compared, without exceptions. Nine pairs overlap, all of them joined pieces that are meant to reach into each other: tower head in tower foot 0.50 m, land arch in tower foot 0.35 m, arch shoes in the springing stones 0.32 m, portal and first bay of the yard hall 0.40 m, front, back and bay of the hangar 0.12 m. Nothing else touches.
* **Joints seen close:** a separate test looks for faces of two neighbouring pieces that lie in the same plane (they would flicker). None is left in the four places.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) gets from the middle of the bridge to both ends of the land arches and on to both footways, from the quay to the back of the shipyard hall, and from the runway over the apron into the hangar. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 25 of 25 pieces face outward. A second test looks from outside for places where one sees into a hollow mesh: nothing found (limit 0.3 % of the surface).
* **Files:** every FBX was imported again into an empty Blender scene: 25 files, no failure and no notice. Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** slivers without thickness at both ends of `YardHall_Bay6`; tufts of grass on the runway slabs without texture coordinates; open backs on the hubs of the clock hands; mortar sheets behind the stones that met in the same plane at the corners of the towers; open gaps between the springing stones and the walls of the land arches; two door leaves of the hangar that stood 6 cm in each other; bearing plates of the arch and a string course of the land arch that lay in one plane with the stones beside them.
* **Left as it is:** `YardHall_GlassGable` has two spots of 24 cm² where two faces of the same iron lie in one plane, on the underside at the plinth.

## Known weak points
* Nothing here has been seen in Unreal.
* **Triangle counts above 100,000:** `ArchBridge_TowerFoot` 134,048, `ArchBridge_Span24` 127,034, `ArchBridge_LandArch8m` 116,604, `ArchBridge_TowerHead` 103,834. They count on Nanite. Without Nanite they need LODs.
* **The bridge lattice is thin.** Bars of 60 to 90 mm may shimmer from the far side of the harbour. Check it with temporal anti-aliasing; a far version with a painted lattice may be needed.
* **Much glass in the hall.** The vault of every bay is translucent. Several bays behind each other are drawn through each other; watch the frame time.
* **The tower is closed.** Door, shaft and clock storey have no inside. The gate in the base is a niche with a closed door.
* **The clock does not run by itself,** the bell does not swing, the windsock does not blow and the hangar doors do not slide. The parts have their pivots where the motion needs them.
* **Repeats:** three equal shafts show the same stones. Turn every second one by 90 degrees, as the test layout does.
* **Sizes are rules of thumb.** Iron sections, spans and foundations were chosen for plausible proportions, not calculated.
* **My reading of the pictures:** the pictures show the landmarks from one side only. Backs, insides and the joints to the town are my own additions. The dial has twelve strokes; whether Orra counts twelve hours is not known to me.
