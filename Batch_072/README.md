# Batch_072 - Street and shore pieces of the concept pictures

37 meshes in six groups that the concept pictures show and the catalogue did not have: **overhead line for the tram**, **working bicycles**, **salt works**, an **iron conservatory**, a **long timber footbridge** and the **horned bell on the headland**, plus a small clock with the same horns.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row that lies closest to it.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**.

## 1. Overhead line for the tram (`1413`, `1414`)
The wire hangs 4.90 m above the rails, where the bow of the tram `ORRA-1418` reaches it. Masts stand 2.60 m from the middle of the track.

| Piece | For | Remark |
|---|---|---|
| `Overhead_MastOneTrack` | straight single track | one every 20 m |
| `Overhead_MastTwoTracks` | double track `1413` | carries both wires |
| `Overhead_MastPull` | curve, end of the line | back stay needs 2.7 m of ground behind the mast |
| `Overhead_WallRosette` | house wall, 5.72 m above the street | holds a span wire; needs a flat piece of wall 25 cm wide |
| `Overhead_SpanWire8m`, `Overhead_SpanWire11m` | one track, double track | 8.42 and 11.42 m from house front to house front |
| `Overhead_ContactWire20m` | straight | 20 m from clip to clip |
| `Overhead_ContactWire_Curve` | curve `0914` | two pieces for the full curve of two track pieces |
| `Overhead_EndTension4m` | end of the line | |
| `Overhead_SwitchPillar` | pavement | |

* Track with setts: `0913` (4 m), curve `0914`, double track `1413`. Stand the tram 0.28 m below the street level, its wheels have their own zero.
* The wires are 15 mm thick, more than real ones, so that they do not break up into dots. Turn off their shadows if they flicker.
* No current, sparks or movement are included.

## 2. Bicycles (`1401`, `1404`)
`Bicycle_TwoCrates` with a crate in front and behind (as at the fish market), `Bicycle_StepThrough` with a willow basket, `CargoTricycle_BoxFront` with a box between the front wheels, `Bicycle_Stand5` for five bicycles. The first two rest on their stands. Wheels, pedals and handlebar are part of the piece and do not turn.

## 3. Salt works (`1150`, `1152`, `1239`)
* `SaltPan_Brine` and `SaltPan_Raked`: 8 x 6 m, join on all four sides, 0.5 m walkway of flat stones between them, 16 cm above the floor.
* `SaltPan_Channel4m` and `SaltPan_ChannelGate`: raised feed channel, 1.0 m wide, between two rows of pans. Two pieces make the length of one pan.
* `SaltShed_Bay4m`, `SaltShed_End` (both ends: turn it by 180 degrees for the other one), `SaltShed_Heap`, `SaltShed_ToolRack`. Open to the front, 6 m deep.
* The brine is an opaque, very smooth material, not a water shader.

## 4. Iron conservatory (`1216`)
* `Conservatory_Bay4m`, `Conservatory_DoorBay4m`, `Conservatory_EndWall` (the same piece for both ends), `Conservatory_DoorLeaf` (the same piece for both leaves), `Conservatory_Steps`, `Conservatory_GardenChair`.
* It leans against a house. **The back is open and needs a plain wall at least 5.6 m high above its floor**; the face of the wall is y = 0. The floor lies 0.60 m above the garden.
* Terrace 1.8 m deep behind the columns, room 2.7 m deep behind the glass screen.

## 5. Bracket clock (`1280`)
`BracketClock_TwoHorns`: two-faced, 0.52 m across, twelve strokes, no figures, crowned by two copper leaves. Hands are fixed.

## 6. Long timber footbridge (`1115`)
* `TrestleWalk_Span5m` with 3.0 m between the rails; one `TrestleWalk_Bent` under every joint, a `TrestleWalk_BentBraced` at every third or fourth. `TrestleWalk_LookoutBay5m` replaces a span and has a bench. `TrestleWalk_Landing` is the stone end at the shore and needs no bent.
* z = 0 is the deck, level with the quay: high water -0.90, mean -1.60, low -2.40. The weed on the piles fits these heights. Piles reach to -5.2 m.
* On long runs turn every second span by 180 degrees, so that the boards do not repeat.

## 7. Headland bell (`1096`)
`HeadlandBell_Drum` (7 m across, 3.2 m high, closed door, no room inside), `HeadlandBell_Horns` (10.4 and 9.2 m, unequal, both bent the same way) and `HeadlandBell_Bell` with a rope. It is the sister of the horned clock tower of Batch_070, not a copy of its crown.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1413_Overhead_MastOneTrack | companion | 0.68 x 3.25 x 7.09 | one-off | 3,952 | 4 | on the street under the mast; the arm points to -Y (Unreal: +Y) |
| ORRA-1413_Overhead_MastTwoTracks | companion | 0.67 x 5.85 x 7.49 | one-off | 4,604 | 4 | on the street under the mast; the arm points to -Y (Unreal: +Y) |
| ORRA-1413_Overhead_MastPull | companion | 0.67 x 3.09 x 6.89 | one-off | 4,164 | 5 | on the street under the mast; the eye looks to -Y (Unreal: +Y), the stay leads back to +Y |
| ORRA-1413_Overhead_WallRosette | companion | 0.34 x 0.22 x 0.34 | one-off | 1,160 | 1 | middle of the plate on the wall face; the eye looks to -Y (Unreal: +Y) |
| ORRA-1413_Overhead_SpanWire8m | companion | 0.17 x 8.01 x 0.84 | one-off | 2,592 | 2 | on the rail head in the middle of the track, straight under the contact wire |
| ORRA-1413_Overhead_SpanWire11m | companion | 0.17 x 11.01 x 0.84 | one-off | 3,076 | 2 | on the rail head in the middle between the two tracks |
| ORRA-1413_Overhead_ContactWire20m | companion | 20 x 0.01 x 0.07 | 20 x 0 x 0 | 336 | 1 | on the rail head at the start of the piece, straight under the wire; runs along +X |
| ORRA-1414_Overhead_ContactWire_Curve | companion | 4.6 x 3.83 x 0.84 | one-off | 1,508 | 3 | on the rail head at the start of the curve, straight under the wire; leaves along +X and turns to +Y (Unreal: -Y) |
| ORRA-1413_Overhead_EndTension4m | companion | 4.01 x 0.12 x 0.86 | one-off | 1,576 | 1 | on the rail head at the last clip of the line, straight under the wire; the pull goes to +X |
| ORRA-1413_Overhead_SwitchPillar | companion | 0.87 x 0.69 x 2.2 | one-off | 2,072 | 2 | on the pavement in the middle of the plinth, door side to -Y (Unreal: +Y) |
| ORRA-1401_Bicycle_TwoCrates | companion | 1.87 x 0.58 x 1.09 | one-off | 18,740 | 6 | on the ground under the middle of the wheels, front to +X |
| ORRA-1401_Bicycle_StepThrough | companion | 1.87 x 0.58 x 1.12 | one-off | 25,956 | 5 | on the ground under the middle of the wheels, front to +X |
| ORRA-1404_CargoTricycle_BoxFront | companion | 2.19 x 0.99 x 1.06 | one-off | 17,764 | 7 | on the ground, 0.47 m behind the axle of the two front wheels, front to +X |
| ORRA-1401_Bicycle_Stand5 | companion | 2.47 x 0.63 x 0.6 | one-off | 4,384 | 4 | on the pavement in the middle; bicycles roll in from -Y (Unreal: +Y) |
| ORRA-1150_SaltPan_Brine | companion | 8 x 6 x 0.33 | 8 x 6 x 0 | 10,920 | 5 | corner of the module, z = 0 on the ground beside the pans |
| ORRA-1150_SaltPan_Raked | companion | 8 x 6 x 0.7 | 8 x 6 x 0 | 38,216 | 12 | corner of the module, z = 0 on the ground beside the pans |
| ORRA-1152_SaltPan_Channel4m | companion | 4 x 1.01 x 0.54 | 4 x 0 x 0 | 2,344 | 3 | start of the piece at the lower long edge, z = 0 on the ground; runs along +X, 1.00 m wide |
| ORRA-1152_SaltPan_ChannelGate | companion | 4 x 1.33 x 1.18 | 4 x 0 x 0 | 3,702 | 7 | start of the piece at the lower long edge, z = 0 on the ground; runs along +X, 1.00 m wide |
| ORRA-1239_SaltShed_Bay4m | companion | 4 x 7 x 4.86 | 4 x 0 x 0 | 62,868 | 6 | front corner of the bay on the ground; the open front looks to -Y (Unreal: +Y) |
| ORRA-1239_SaltShed_End | companion | 0.66 x 7 x 4.86 | one-off | 54,092 | 3 | front corner on the joint to the last bay, on the ground; outside to +X |
| ORRA-1239_SaltShed_Heap | companion | 4.08 x 4.14 x 1.58 | one-off | 8,594 | 3 | middle of the large heap on the ground |
| ORRA-1239_SaltShed_ToolRack | companion | 2.26 x 1.43 x 2.47 | one-off | 10,434 | 5 | on the ground in the middle of the rack; tools lean on the side towards -Y (Unreal: +Y) |
| ORRA-1216_Conservatory_Bay4m | companion | 4 x 4.87 x 6.34 | 4 x 0 x 0 | 35,942 | 16 | on the floor at the start of the bay, on the face of the house wall; the garden side looks to -Y (Unreal: +Y) |
| ORRA-1216_Conservatory_DoorBay4m | companion | 4 x 4.87 x 6.34 | 4 x 0 x 0 | 33,718 | 14 | on the floor at the start of the bay, on the face of the house wall; the garden side looks to -Y (Unreal: +Y) |
| ORRA-1216_Conservatory_DoorLeaf | companion | 0.96 x 0.16 x 2.35 | one-off | 1,684 | 1 | axis of the hinges at the lower edge; the closed leaf runs along +X |
| ORRA-1216_Conservatory_EndWall | companion | 0.27 x 4.86 x 6.19 | one-off | 14,238 | 5 | on the floor in the plane of the joint, on the face of the house wall |
| ORRA-1216_Conservatory_Steps | companion | 2.63 x 1.19 x 0.87 | one-off | 876 | 5 | middle of the upper edge, level with the terrace floor, on the front of the plinth |
| ORRA-1216_Conservatory_GardenChair | companion | 0.62 x 0.73 x 0.96 | one-off | 3,244 | 4 | on the floor under the middle of the seat; faces -Y (Unreal: +Y) |
| ORRA-1280_BracketClock_TwoHorns | companion | 0.21 x 0.88 x 0.86 | one-off | 6,036 | 2 | on the wall face at the height of the clock's axis; the bracket reaches to -Y (Unreal: +Y) |
| ORRA-1115_TrestleWalk_Span5m | companion | 5 x 3.48 x 1.6 | 5 x 0 x 0 | 11,666 | 5 | start of the span on the centre line, z = 0 on the deck; runs along +X |
| ORRA-1115_TrestleWalk_Bent | companion | 0.52 x 4.15 x 4.89 | one-off | 15,364 | 6 | under the joint of two spans, on the centre line at deck level |
| ORRA-1115_TrestleWalk_BentBraced | companion | 3.64 x 4.34 x 4.89 | one-off | 21,930 | 15 | under the joint of two spans, on the centre line at deck level |
| ORRA-1115_TrestleWalk_LookoutBay5m | companion | 5 x 5.43 x 6.46 | 5 x 0 x 0 | 28,230 | 17 | start of the span on the centre line, z = 0 on the deck; runs along +X, the platform lies on the +Y side (Unreal: -Y) |
| ORRA-1115_TrestleWalk_Landing | companion | 2.84 x 4.29 x 5.99 | one-off | 34,950 | 6 | on the centre line at the joint to the first span, z = 0 on the deck; the land lies towards -X |
| ORRA-1096_HeadlandBell_Drum | companion | 7.28 x 7.32 x 4.5 | one-off | 23,256 | 9 | middle of the drum, z = 0 on the rock beside it; the door looks to -Y (Unreal: +Y) |
| ORRA-1096_HeadlandBell_Horns | companion | 5.28 x 2.05 x 10.44 | one-off | 30,716 | 13 | middle of the drum, z = 0 on its paved top |
| ORRA-1096_HeadlandBell_Bell | companion | 0.92 x 1.03 x 2.86 | one-off | 5,100 | 2 | axle of the bell; it swings round local X |

### Notes per asset

* **ORRA-1413_Overhead_MastOneTrack**: Bracket mast for one tram track: fluted green cast iron on a stone block, tube arm with stay and forged scroll, porcelain bell and bronze clip. Stands 2.60 m from the centre of the track, one mast every 20 m, which is five street-track pieces of 4 m. The wire hangs 4.90 m above the rail head: the pole wheel of the tram ORRA-1418 runs at 4.87 m.
* **ORRA-1413_Overhead_MastTwoTracks**: Bracket mast that carries both wires of the double street track ORRA-1413 (tracks 2.60 m apart) from one side of the street. Longer arm with two stays, thicker shaft than the mast for one track.
* **ORRA-1413_Overhead_MastPull**: Strong mast for the places where the wire pulls sideways: ends of the line, curves and streets without houses on one side. Takes a span wire or the end piece at 5.72 m. The back stay needs 2.7 m of ground behind the mast; a guard tube marks it at head height.
* **ORRA-1413_Overhead_WallRosette**: Cast rosette that holds a span wire on a house wall. Set it 5.72 m above the street, on stone or brick between two windows, never on plaster over a hollow wall.
* **ORRA-1413_Overhead_SpanWire8m**: Span wire across a street with one track: 8.00 m from eye to eye, so 8.42 m between two house fronts with rosettes. Turnbuckle and strain insulator at both ends. For other widths scale the piece along Y between 0.9 and 1.1 at most; beyond that ask for a new length.
* **ORRA-1413_Overhead_SpanWire11m**: Span wire across a wide street with the double track ORRA-1413: 11.00 m from eye to eye, so 11.42 m between two house fronts with rosettes, two clips 2.60 m apart.
* **ORRA-1413_Overhead_ContactWire20m**: Contact wire from clip to clip, 20 m with 5.5 cm of sag. 15 mm thick, a good deal more than a real wire, so that it does not break up into dots at a distance; still check it with the anti-aliasing of the project.
* **ORRA-1414_Overhead_ContactWire_Curve**: Contact wire over the curve of the street track ORRA-0914 (radius 12 m, 22.5 degrees), with a pull-off to the outside in the middle. The wire runs in two straight chords and leaves the centre line by 5.8 cm at most. Hook the pull-off to a strong mast or a rosette 3.2 m outside the track centre. Every joint between two curve pieces needs a pull-off too: put a bracket mast or a span wire there.
* **ORRA-1413_Overhead_EndTension4m**: End of the line: the contact wire climbs over two insulators and a turnbuckle to the eye of a strong mast, 4.00 m behind the last clip.
* **ORRA-1413_Overhead_SwitchPillar**: Switch pillar of the tram line, 1.9 m high, cast iron on a stone block, louvred door with a brass plate without writing. One every few hundred metres next to a mast or against a house wall. The door is part of the piece and does not open.
* **ORRA-1401_Bicycle_TwoCrates**: Delivery bicycle after the fish-market picture: green painted steel frame, 28-inch wheels, rod levers, sprung leather saddle, closed chain case, brass lamp, an open slatted crate in front and a larger one behind. Stands on its fold-down stand. Wheels, pedals and handlebar are part of the piece and do not turn.
* **ORRA-1401_Bicycle_StepThrough**: Bicycle with a low step-through frame, so that it can be ridden in a long skirt: two curved tubes instead of a top bar, cord net over the rear wheel, woven willow basket on the handlebar, small rear carrier. Same wheels, saddle and stand as the bicycle with crates, different frame and load.
* **ORRA-1404_CargoTricycle_BoxFront**: Box tricycle for deliveries: painted plank box 0.94 x 0.67 x 0.46 m with a cambered lid between two 24-inch wheels, one driven wheel behind, push bar for steering. Lid closed and not movable. Turns on a 2 m wide lane.
* **ORRA-1401_Bicycle_Stand5**: Bicycle stand for five front wheels, 42 cm apart, green iron between two stone feet. Hoops 7.2 cm apart hold the 4 cm tyres of this set. The front wheel axle stands over the marked place.
* **ORRA-1150_SaltPan_Brine**: Evaporation pan, 8 x 6 m, with a finger of rose-coloured brine over the salt floor. Pans butt on all four sides: each carries half of the 0.5 m walkway of flat stones. The brine is an opaque, almost mirror-smooth material, not water shading: it is 7 cm deep in the mesh and needs no water plane. Mirror every second pan so that the salt rafts do not repeat.
* **ORRA-1150_SaltPan_Raked**: The same pan at harvest: drained, the wet floor combed by the rake, salt drawn into four windrows and three first heaps. Joins the pan with brine on every side. Windrows are up to 0.22 m high and can be stepped over; their collision is a low box.
* **ORRA-1152_SaltPan_Channel4m**: Raised feed channel between two rows of pans: brine stands at 0.30 m, 23 cm above the floor of the pans, so that it can run down into them. Two pieces make the length of one pan. The outside is flush with the kerbs of the pans on both sides.
* **ORRA-1152_SaltPan_ChannelGate**: Feed channel with a wooden slide on each side. The slide towards -Y is drawn up and a thin run of brine falls into the pan; the slide towards +Y is shut. The run falls 11 cm out from the channel, so the piece needs a pan or a basin there. The slides are part of the piece.
* **ORRA-1239_SaltShed_Bay4m**: One bay of the open salt shed: clay-tile roof on a king-post truss in the middle of the bay, one timber post on a stone foot in front, stone wall behind, lantern. Bays butt every 4 m; close both ends with the end wall. Clear height under the tie beam 2.58 m.
* **ORRA-1239_SaltShed_End**: Gable wall of the salt shed with its roof edge. Front and back halves have the same outline: at the other end of the shed turn the piece by 180 degrees and set it on the point 'shed back corner'.
* **ORRA-1239_SaltShed_Heap**: Heap of drained sea salt, 3.5 m wide and 1.55 m high, with a smaller one beside it and a barrow plank. Fits one bay of the salt shed or stands beside the pans. Grey-white, not snow-white, so that it does not burn out in the low sun.
* **ORRA-1239_SaltShed_ToolRack**: Timber rack with two wide wooden rakes, a wooden shovel and a willow basket of salt. No iron parts touch the salt: iron would rust and stain it. Tools and basket are part of the piece.
* **ORRA-1216_Conservatory_Bay4m**: Closed bay, 4 m long. Terrace 1.8 m deep behind the columns, room 2.7 m deep behind the screen, curved glass roof from 3.30 m at the gutter to 5.35 m at the wall. The back is open: it needs a plain house wall at least 5.6 m high above this floor. The floor lies 0.60 m above the garden.
* **ORRA-1216_Conservatory_DoorBay4m**: Bay with a double door, clear opening 1.91 x 2.37 m. Hang the door leaf twice: on 'hinge left' as it is, on 'hinge right' turned by 180 degrees. Terrace 1.8 m deep behind the columns, room 2.7 m deep behind the screen, curved glass roof from 3.30 m at the gutter to 5.35 m at the wall. The back is open: it needs a plain house wall at least 5.6 m high above this floor. The floor lies 0.60 m above the garden.
* **ORRA-1216_Conservatory_DoorLeaf**: Glazed door leaf of the conservatory, 0.945 x 2.355 m, the same on both faces: turned by 180 degrees it is the right-hand leaf. Turn it round local Z to open; both directions are free.
* **ORRA-1216_Conservatory_EndWall**: End of the conservatory, 0.15 m thick and the same on both faces: it closes the left and the right end without turning. The terrace passes through under the iron arch (1.7 m wide, 2.26 m high at the bracket, 2.98 m in the middle), the room behind the screen is closed.
* **ORRA-1216_Conservatory_Steps**: Two broad stone treads and the garden itself make three risers of 20 cm up to the terrace, 2.0 m wide between low cheeks. The flat stones on the cheeks carry a plant pot of up to 34 cm.
* **ORRA-1216_Conservatory_GardenChair**: Slatted garden armchair with a flat canvas cushion, 0.60 m wide, seat at 0.49 m, for the terrace of the conservatory. The cushion is part of the piece.
* **ORRA-1280_BracketClock_TwoHorns**: Small two-faced clock on a scrolled bracket, 0.52 m across, crowned by two copper leaves that repeat the horns of the clock tower. Hands are part of the piece and show the same time on both faces. Twelve strokes, no figures. Hang it 2.6 m or more above the floor.
* **ORRA-1115_TrestleWalk_Span5m**: One span of the long timber footbridge, 5 m long, 3.0 m clear between the rails: wide enough for two bicycles to pass. Deck level with the quay. Stand one bent under every joint, a braced one at every third or fourth joint. On long runs turn every second span by 180 degrees, so that the boards do not repeat.
* **ORRA-1115_TrestleWalk_Bent**: Plain bent of the footbridge: cap beam on three piles, the outer two leaning, crossed braces, weed and barnacles between low and high water. Piles reach to -5.2 m, for a sea bed between -4.8 and -2.6 m. On the beach sink the piece no deeper than the deck allows; the piles may disappear in the sand.
* **ORRA-1115_TrestleWalk_BentBraced**: Strong bent with two pairs of piles, a double waling above low water and raking struts that carry both neighbouring spans 1.7 m from the joint. Put it at every third or fourth joint, at bends and next to the lookout bay.
* **ORRA-1115_TrestleWalk_LookoutBay5m**: Span with a platform 3.0 x 1.9 m for a bench and for letting others pass, on two piles of its own. For a platform on the other side turn the piece by 180 degrees and set it on the point 'end'. Needs a bent at both joints like every other span.
* **ORRA-1115_TrestleWalk_Landing**: Stone landing of the footbridge, 2.6 m long and 4.1 m wide: the first span lies on the seat 0.20 m in front of the joint, so no bent is needed here. Walls go down to -4.6 m; bury the back and the sides in the shore. Path width between the low walls 3.4 m.
* **ORRA-1096_HeadlandBell_Drum**: Stone drum of the headland bell, 7 m across and 3.2 m high, foundation 0.30 m into the ground: closed boarded door (no room behind it), paved top with an iron railing, climbing irons at the back for whoever looks after the bell.
* **ORRA-1096_HeadlandBell_Horns**: Two horns of copper sheet on iron shoes, 10.4 and 9.2 m high, both bent towards +X as if by the sea wind, with an oak beam for the bell between them. Seen from the sea or from the town, look along Y. Sister of the clock tower, not its copy: unequal horns, timber beam, no clock.
* **ORRA-1096_HeadlandBell_Bell**: Bell of the headland, 0.92 m wide, copper-green outside, with timber yoke, clapper, swing lever and a rope that ends 1.6 m above the top of the drum. Swings round local X, up to 30 degrees to each side. The rope is stiff and swings with it.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrinePan | 2.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SeaSalt | 1.0 | 1024 px |  |
| M_BM_TernePlate | 2.0 | 2048 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TyreRubber | 0.5 | 512 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 26 passed clean, 11 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1413_Overhead_SpanWire8m: pivot: origin is 4.909 m outside the bounds
* ORRA-1413_Overhead_SpanWire11m: pivot: origin is 4.909 m outside the bounds
* ORRA-1413_Overhead_ContactWire20m: pivot: origin is 4.831 m outside the bounds
* ORRA-1414_Overhead_ContactWire_Curve: pivot: origin is 4.881 m outside the bounds
* ORRA-1413_Overhead_EndTension4m: pivot: origin is 4.886 m outside the bounds
* ORRA-1401_Bicycle_StepThrough: texel_density: M_BM_RopeFibre: 6.4x the density its 0.125 m tile implies
* ORRA-1239_SaltShed_ToolRack: pivot: origin is 0.011 m outside the bounds
* ORRA-1280_BracketClock_TwoHorns: normals: 0 zero-length/non-finite, 1.07% of corners oppose their face
* ORRA-1115_TrestleWalk_Bent: pivot: origin is 0.325 m outside the bounds
* ORRA-1115_TrestleWalk_BentBraced: pivot: origin is 0.324 m outside the bounds
* ORRA-1096_HeadlandBell_Bell: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* Glass: `M_BM_HallGlass` (conservatory, bicycle lamps, clock) and `M_BM_HarborGlass` (lanterns) are **translucent**; `M_BM_LampGlow` is a plain **emissive** colour without textures. All are listed under `materials` in the manifest.
* `M_BM_HarborWeed` on the piles is **two-sided** (named in the manifest under `two_sided`).
* New here: `M_BM_SeaSalt`, `M_BM_BrinePan`, `M_BM_LeatherTan`. All others are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of Batch_005, 019, 024, 026 and 044. Water, grass and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** the six test places (street, end of the line, salt works, headland, garden, footbridge) were put together on their connection points: 44 joints, widest gap 0.00 mm. The contact wire ends in the clips of span wire and mast without an offset.
* **Overlaps:** every pair of collision bodies was compared, without exceptions. Those that overlap are meant to: a bicycle stands with its wheel in the stand (0.23 m), the roof timbers of neighbouring salt shed bays share 0.08 m. Nothing else touches.
* **Joints seen close:** no faces of two neighbouring pieces lie in the same plane.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches every target: along the street and past the masts, round the salt pans and into the shed, up the steps and through the door of the conservatory, over the footbridge from landing to landing and into the lookout bay. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 37 of 37 pieces face outward. A second test looks from outside for places where one sees into a hollow mesh: only the open rims of the clay tiles at the cut ends of `SaltShed_Bay4m` (0.31 % of the surface, covered by the next bay or the end wall).
* **Files:** every FBX was imported again into an empty Blender scene: 37 files, no failure. 11 files carry a notice: origin outside the body on purpose at eight pieces (wires hang above their origin), rope with a finer texture than its nominal tile on two, and 1 % of steep corner normals on the bracket clock. Results per piece are in `validation/`.
* **What the checks and pictures found and what was corrected before delivery:** cut ends of floors, posts and glass edges were open, because the cutting routine skipped bodies with sharp corners; light showed through under the gable of the salt shed; the two insulators at the end of the line did not touch each other; turquoise water ran out of a channel full of pink brine; the fan lights had no hub; the paint on the clock dial ran in circles.

## Known weak points
* Nothing here has been seen in Unreal.
* **Thin parts** (wires, spokes, cables, glazing bars) may shimmer in the distance. Check them with temporal anti-aliasing.
* **Everything is static.** Wheels, bell, clock hands, sluice boards and doors do not move, the brine does not flow.
* **The conservatory needs a house.** Without a wall behind it the back is open.
* **The end faces of single bays are only closed, not finished.** At the end of a row always set the end wall.
* **Sizes are rules of thumb.** Masts, bents and glass roof were chosen for plausible proportions, not calculated.
* **My reading of the pictures:** they show most of these things from one side and partly hidden. Backs, undersides, the switch pillar, the channel gates and the inside of the salt shed are my own additions.
* **The strip under the eaves of the salt shed is open** on purpose, so that air passes over the salt.
* **Open question:** the dials of the bracket clock and the horned clock tower have twelve strokes. Whether Orra divides its day into twelve is not known to me.
