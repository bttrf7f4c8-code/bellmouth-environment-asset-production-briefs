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

