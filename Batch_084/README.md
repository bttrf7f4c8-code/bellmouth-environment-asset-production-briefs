# Batch_084 - Third pass on the concept pictures

Batch_082 listed what still differed between the layouts and the concept pictures. This folder holds **27 meshes** made from that list, and seven layouts once more with these pieces in place.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Harbour
* `1406_CabinBoat11m_GreenHull`: the boat that lies in front in two of the pictures. 11 x 3.8 m, pointed at both ends, dark green hull with a cream stripe, thick rope round the bow, varnished cabin with sloping windows, open on both sides, inside a made-up bunk, shelf with books and the helm; tanned sail furled on its boom, green crane arm, cases and a chart table on the foredeck. Pivot on the waterline amidships, bow towards +X. Links: `boarding`, `fender ... 1` to `4` on both sides (hang `0909_BoatFender_CorkInNet` of Batch_077 there), `mooring line ...`, `lamp cabin`, `lamp helm`, `crane hook`.
* `0085_MooringLine_Slack4m4`, `0085_MooringLine_FallingAway4m`: two more lines for the iron mushroom bollard: to a boat that lies level with the quay, and down to a boat 0.65 m lower.

## 2. Farm
`1216_LongGlasshouse_...`: a second glasshouse, with a pitched roof that bends down to a low front wall and long roof lights that stand open, as in the farm picture. Bays of 3 m, any number in a row.

| Piece | Use |
|---|---|
| `_Bay3m`, `_VentBay3m`, `_DoorBay3m` | plain bay, bay with the open roof light, bay with the door opening. Pivot: start of the bay on the outer face of the front wall |
| `_Gable` | end wall. At the start of the row at x = 0; at the far end turned by 180 degrees |
| `_DoorLeaf` | sliding door on rollers. Place it at the link `door leaf shut` or `door leaf open` of the door bay, same yaw as the bay |
| `_DownPipe` | copper pipe with a green foot from the gutter to just above the ground, at a joint between two bays |

`1216_GlassHall_VineRow` of Batch_025 fits inside.

## 3. River bridge
Pieces for the stone bridge of Batch_027 (`1116_StoneBridge_...`), same road height, width and joints:

| Piece | Takes the place of |
|---|---|
| `_RiverPier_LowPyramid` | `_RiverPier`: low battered pier with a stepped pyramid instead of a drum with a cone |
| `_FloodArch_Wide` (4.6 m) | first part of `_FloodArch_RoundDoor`: the arch alone, wider |
| `_BatteredAbutment_BronzeDoor` (6.0 m) | second part: leaning wall with sloping coping and a round-headed bronze door in a deep niche |
| `_PierPipe_OverParapet` | `_ClampedPipe_LeftHand`: rises from the pyramid and goes over the parapet. Put it 1.0 m after the start of the pier |

The door does not open. Its rings are plain rings and stand for nothing.

Moss and stones for the river:

| Piece | Use |
|---|---|
| `_RiverMoss_PierLowPyramid`, `_RiverMoss_AbutmentBronzeDoor` | thick moss grown on exactly this pier and this abutment. Same place, same turn, same scale as the bridge piece. The water line lies at z = -5.0. Leave them out for a clean bridge |
| `1156_RiverStones_LooseSpread4m` | about 4 x 3 m of loose round stones from walnut to loaf size. Tilt it to the slope of the bank |
| `1156_RiverStones_WaterWornGroup` | two large and four small round stones, some moss |
| `1156_RiverBoulder_WaterWorn` | one round boulder, 1.5 m, with moss on its back |

The library had gravel beds and angular rocks, but no loose round river stones and no thick moss at the water line; both stand out in the concept picture.

## 4. Pump hall and gorge
* `1260_PumpHall_RibCoverPlates`: closes a rib of the hall (`1260_PumpHall_ArchedBay`) to a box with rows of rivets. One at every joint between bays, x = 0, 4, 8 ...
* `1249_CopperMain_Bay4m`, `1249_CopperMain_EndCap`: copper pipe along the wall, one piece per bay, with a short valved branch into the wall.
* `1249_SluiceStand_BigScrew`: green stand with a coarse screw and hand wheel for the crest of the weirs.
* `1260_PumpHall_KerbStone_Towel`: kerb stone with a brown bath towel thrown over it.
* `1248_MainPipe_CopperBendsOverFlange`: four copper pipes that climb over a flange of the big main.

## 5. Street
`1120_LaneSteps_IronRails_2m45`: fourteen steps up to 2.45 m between side walls, with green rails; the two lowest steps reach out on the open side.

## 6. Hills
`1140_FarHill_RockyScrub260m` and `1140_FarHill_RockyRidge380m`: hills with rock between scrub and trees, for the engine house, river and farm pictures. The trees are the tree pictures of Batch_082 (`M_BM_TreeCards`). Its three textures were replaced by a second edition on 28 December 2026 (crowns with light and shade instead of smooth green paddles, see Batch_082); the meshes did not change, and the `_assembly_*` pictures of this batch still show the first edition. For distances of more than about 120 m.

## 7. The layouts
Seven layouts of Batch_082 once more. Each folder `validation/scenes/<name>/` holds `placements.csv` (Unreal values), `layout.json` and the overlap check. Import the batches in the list first. The ground in the pictures is a stand-in (`ground.json`), not a mesh for the game. Triangles are the sum of all placed pieces in millions, without levels of detail (Batch_081 and Batch_083 have lighter plants).

| Layout | Pieces | Different meshes | Million triangles | From batches | What still differs from the concept picture |
|---|---:|---:|---:|---|---|
| `engine` | 124 | 45 | 5.1 | 004 014 015 019 021 023 024 044 069 073 074 076 077 079 080 082 084 | no people; the glass of the hall is paler, so it glows less than in the picture; the town houses are plain |
| `farm` | 370 | 46 | 15.0 | 002 007 009 013 015 025 026 027 030 060 072 074 076 079 080 082 084 | no people, no market stalls, no fence posts; the roof of the glasshouse is rounder than in the picture and runs through in one piece; the town is pink and plain; the pear bough ends as a cut bough |
| `gorge` | 2067 | 52 | 76.1 | 007 023 030 031 033 052 073 076 077 078 080 082 084 | the valley closes in woods instead of opening to the sea, and the stone bridge at its end hardly shows; fewer trees on the rock faces; the white water lies in even bands |
| `harbour` | 163 | 59 | 4.9 | 004 005 010 012 014 019 029 044 056 063 069 070 071 076 077 080 082 084 | no people; the roof of the boat's cabin is bare; the cargo steamer is mostly hidden behind the mast |
| `pumphall` | 104 | 22 | 2.2 | 023 076 080 082 084 | no people, no steam, no play of light on the floor of the basin; the towel is smooth; the lamps are white; the pumps stand further back |
| `river` | 1227 | 48 | 61.3 | 002 004 007 024 027 030 031 038 052 074 079 082 084 | nobody poles the boat; the light is flatter and the barrel of the arch paler; no white water behind the boat; the far hill is lower; the pipe ends above the parapet; the door is seen at a slant, so the second picture shows it from the bank |
| `street` | 222 | 72 | 4.2 | 001 005 007 008 009 015 018 019 023 024 026 029 044 072 074 076 077 080 082 084 | no people; the sea hardly shows between the houses; the houses are plastered and pale instead of weathered stone with wisteria; even cobbles instead of worn slabs; the overhead wires look too red; no oven behind the counter |

`market`, `garden` and `airfield` stay as they are in Batch_082, `kitchen` as in Batch_080, `spring` as in Batch_079. People and animals of the pictures are missing in all of them: characters are not part of this library.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1406_CabinBoat11m_GreenHull | companion | 11.77 x 3.95 x 9.14 | one-off | 192,305 | 62 | on the waterline amidships; the bow points to +X |
| ORRA-0085_MooringLine_Slack4m4 | companion | 4.8 x 0.32 x 0.55 | one-off | 27,212 | 0 | axis of the bollard at the quay surface, line towards +X |
| ORRA-0085_MooringLine_FallingAway4m | companion | 4.36 x 0.32 x 0.99 | one-off | 25,724 | 0 | axis of the bollard at the quay surface, line towards +X |
| ORRA-1216_LongGlasshouse_Bay3m | companion | 3.04 x 5.83 x 4.91 | one-off | 73,608 | 12 | start of the bay on the outer face line of the front wall, on the ground; the bay runs to x = +3 |
| ORRA-1216_LongGlasshouse_VentBay3m | companion | 3.04 x 5.83 x 5.35 | one-off | 89,928 | 14 | start of the bay on the outer face line of the front wall, on the ground; the bay runs to x = +3 |
| ORRA-1216_LongGlasshouse_DoorBay3m | companion | 3.04 x 5.86 x 4.91 | one-off | 70,800 | 16 | start of the bay on the outer face line of the front wall, on the ground; the bay runs to x = +3 |
| ORRA-1216_LongGlasshouse_DoorLeaf | companion | 1.44 x 0.17 x 2.19 | one-off | 11,988 | 1 | lower front corner (start of the leaf), middle of its thickness |
| ORRA-1216_LongGlasshouse_Gable | companion | 0.4 x 5.61 x 5.19 | one-off | 51,168 | 8 | corner of the house at the start of the row, on the ground; the gable looks to -X and lies at x = 0 |
| ORRA-1216_LongGlasshouse_DownPipe | companion | 0.25 x 0.3 x 2.26 | one-off | 6,536 | 1 | centre of the outlet under the gutter |
| ORRA-1260_PumpHall_RibCoverPlates | companion | 0.36 x 13.1 x 7.48 | one-off | 46,276 | 12 | centre line of the hall at the rib, z = 0 on the floor; same place as the joint between two bays |
| ORRA-1249_SluiceStand_BigScrew | companion | 0.5 x 0.56 x 2.44 | one-off | 15,148 | 4 | on the platform behind the lip of the weir; the guides hang down in front of it (-Y) |
| ORRA-1249_CopperMain_Bay4m | companion | 4 x 0.52 x 0.8 | one-off | 6,664 | 2 | axis of the pipe at the start of the bay; the wall is 0.36 m behind it (+Y) |
| ORRA-1249_CopperMain_EndCap | companion | 0.1 x 0.26 x 0.26 | one-off | 708 | 1 | axis of the pipe at its end; the cap looks to +X |
| ORRA-1260_PumpHall_KerbStone_Towel | companion | 0.79 x 0.83 x 0.7 | one-off | 36,380 | 1 | centre of the base at ground level |
| ORRA-1248_MainPipe_CopperBendsOverFlange | companion | 0.48 x 1.61 x 1.62 | one-off | 15,388 | 5 | axis of the main pipe (+X along the pipe); the front legs hang down on -Y |
| ORRA-1140_FarHill_RockyScrub260m | companion | 260 x 150 x 63.69 | one-off | 31,532 | 0 | foot of the hill, middle of the front edge at ground level; the hill rises towards +Y |
| ORRA-1140_FarHill_RockyRidge380m | companion | 380 x 200 x 83.72 | one-off | 35,297 | 0 | foot of the ridge, middle of the front edge at ground level; rises towards +Y |
| ORRA-1116_StoneBridge_RiverPier_LowPyramid | companion | 2.63 x 9.32 x 6.89 | 2 x 0 x 0 | 49,124 | 8 | start of the piece on the centre line, z = 0 at the road |
| ORRA-1116_StoneBridge_FloodArch_Wide | companion | 4.6 x 5.31 x 6.85 | 4.6 x 0 x 0 | 100,750 | 13 | start of the piece on the centre line, z = 0 at the road |
| ORRA-1116_StoneBridge_BatteredAbutment_BronzeDoor | companion | 6 x 7.33 x 6.85 | 6 x 0 x 0 | 122,112 | 9 | river end of the piece on the centre line, z = 0 at the road; the bank lies towards +X |
| ORRA-1116_StoneBridge_PierPipe_OverParapet | companion | 4.04 x 0.56 x 2.92 | one-off | 7,304 | 3 | above the tip of the pier's pyramid (x = 1.0 m of the pier), z = 0 at the road; same Y and Z as the bridge |
| ORRA-1120_LaneSteps_IronRails_2m45 | companion | 5.48 x 2.47 x 3.47 | 5.44 x 0 x 2.45 | 121,796 | 20 | middle of the lowest step's front edge on the street; the flight climbs towards +X |
| ORRA-1156_RiverStones_LooseSpread4m | companion | 4.17 x 2.9 x 0.34 | one-off | 32,970 | 9 | middle of the spread at ground level; the stones are sunk by a third |
| ORRA-1156_RiverBoulder_WaterWorn | companion | 1.9 x 1.52 x 0.89 | one-off | 22,598 | 1 | middle of the boulder at ground or bed level; it is sunk by a quarter |
| ORRA-1156_RiverStones_WaterWornGroup | companion | 1.6 x 1.16 x 0.52 | one-off | 11,269 | 3 | middle of the group at ground or bed level |
| ORRA-1116_StoneBridge_RiverMoss_PierLowPyramid | companion | 2.63 x 9.24 x 3.09 | one-off | 26,978 | 0 | same as the bridge piece it belongs to: start of that piece on the centre line, z = 0 at the road |
| ORRA-1116_StoneBridge_RiverMoss_AbutmentBronzeDoor | companion | 5.99 x 7.17 x 3.91 | one-off | 18,563 | 0 | same as the bridge piece it belongs to: start of that piece on the centre line, z = 0 at the road |

### Notes per asset

* **ORRA-1406_CabinBoat11m_GreenHull**: Cabin boat after the harbour pictures: 11 x 3.8 m, pointed at both ends, dark green carvel hull with a cream stripe, steel-capped rail, thick rope round the bow, varnished cabin with sloping front windows and an opening of 1.6 m on both sides, pole mast through the roof with a furled tanned sail on its boom, green crane arm on the foredeck. 7.9 m high above the water, draught 1.2 m with the keel. The main deck lies 0.46 m above the water, the foredeck 0.58 m higher (one step on each side). There is no gate: one climbs over the rail, 0.55 m above the deck, with a step inside it on both sides (connection points 'boarding'). In the cabin 0.95 m are free between bunk and mast, headroom 1.95 m under the lintels. Chart table, cases, kit bag and books are part of the mesh. Fenders and mooring lines are separate pieces of the library, for the 'fender' and 'mooring line' points.
* **ORRA-0085_MooringLine_Slack4m4**: Slack mooring line, 4.4 m from the bollard to the boat: it clears the edge of the quay up to 0.95 m from the bollard and hangs in a shallow bow. Rope 48 mm, three strands; the eye fits the neck of ORRA-0085_TimberBollard_IronMushroom. Turn it about its origin and stretch it along X by up to 10 % to reach the cleat. No collision.
* **ORRA-0085_MooringLine_FallingAway4m**: Slack mooring line, 4 m from the bollard on a high quay down to a boat whose hawse lies 0.65 m lower: it clears the edge of the quay up to 0.85 m from the bollard. Rope 48 mm, three strands; the eye fits the neck of ORRA-0085_TimberBollard_IronMushroom. Turn it about its origin and stretch it along X by up to 10 % to reach the cleat. No collision.
* **ORRA-1216_LongGlasshouse_Bay3m**: Long glasshouse after the farm picture, 5.4 m wide, 2.56 m to the eaves, 4.65 m to the ridge, bays of 3 m. Rows start with a gable at x = 0; the last gable is turned by 180 degrees around the middle of the house (x = end, y = 5.4). Plain bay: foot wall of squared stones, sash walls on both sides, curved roof with ribs, gutters, tie rod.
* **ORRA-1216_LongGlasshouse_VentBay3m**: Long glasshouse after the farm picture, 5.4 m wide, 2.56 m to the eaves, 4.65 m to the ridge, bays of 3 m. Rows start with a gable at x = 0; the last gable is turned by 180 degrees around the middle of the house (x = end, y = 5.4). Bay with an open strip along the ridge and a raised glazed vent on struts over it.
* **ORRA-1216_LongGlasshouse_DoorBay3m**: Long glasshouse after the farm picture, 5.4 m wide, 2.56 m to the eaves, 4.65 m to the ridge, bays of 3 m. Rows start with a gable at x = 0; the last gable is turned by 180 degrees around the middle of the house (x = end, y = 5.4). Bay with a doorway 1.37 m wide and 1.96 m high, threshold 4.5 cm. The sliding leaf is a separate mesh: hang it at 'door leaf open' or 'door leaf shut'.
* **ORRA-1216_LongGlasshouse_DoorLeaf**: Sliding door of the long glasshouse, 1.44 x 2.02 m, boarded panel below, six lights above, two rollers for the rail over the doorway.
* **ORRA-1216_LongGlasshouse_Gable**: Long glasshouse after the farm picture, 5.4 m wide, 2.56 m to the eaves, 4.65 m to the ridge, bays of 3 m. Rows start with a gable at x = 0; the last gable is turned by 180 degrees around the middle of the house (x = end, y = 5.4). End wall: foot wall, sash bars up to the roof line, closing rib and finial. At the far end of the row place it at (end, 5.4) and turn it by 180 degrees.
* **ORRA-1216_LongGlasshouse_DownPipe**: Copper down pipe of the long glasshouse: funnel, swan neck, collars, a sleeve gone green at the foot. Place it at 'down pipe front' of a bay; it ends 2.22 m lower, 0.30 m above the ground.
* **ORRA-1260_PumpHall_RibCoverPlates**: Cover plates for one rib of ORRA-1260_PumpHall_ArchedBay (Batch_023): closes the two channels of the rib to a box, with rows of rivet heads 4 cm across, butt plates over the joints and shoes on the plinth. Place it at x = 0, 4, 8 ... m, wherever two bays meet. It lies round the old rib and does not replace it.
* **ORRA-1249_SluiceStand_BigScrew**: Sluice stand between two weirs of the pump hall: green cast housing with round openings, coarse screw, hand wheel 0.47 m across at 1.09 m, plank gate in iron guides that reach 1.3 m down. The face of the weir lies at y = -0.10.
* **ORRA-1249_CopperMain_Bay4m**: Copper main of the pump hall, 17 cm thick, one bay of 4 m, flanges at both ends, two brackets and a short branch with a valve that goes into the wall. The pipe itself has no end caps: it always joins the next bay; close a free end with ORRA-1249_CopperMain_EndCap.
* **ORRA-1249_CopperMain_EndCap**: Blind flange for a free end of ORRA-1249_CopperMain_Bay4m. Turn it by 180 degrees for the other end.
* **ORRA-1260_PumpHall_KerbStone_Towel**: Kerb stone at the start of the walk, 0.58 m square and 0.62 m high, with a coarse brown bath towel thrown over it.
* **ORRA-1248_MainPipe_CopperBendsOverFlange**: Four copper pipes, 6.8 cm thick, that climb over a flange of the big main (pipe 0.8 m, flange up to 1.30 m across, e.g. Batch_073 pipe bridge or Batch_078 main pipe). Put the pivot on the axis of the main at the flange.
* **ORRA-1140_FarHill_RockyScrub260m**: Hill with pale crags, 260 x 150 m, about 50 m high: broken rock steps near the top (6 % of the ground faces), 46 loose outcrops, 1164 low trees and bushes made of crossed cards. For 120 m and more: behind the river, the gorge and the farm.
* **ORRA-1140_FarHill_RockyRidge380m**: Long wooded ridge with crags that come through the woods, 380 x 200 m, about 75 m high. 5 % of the ground faces are rock, 45 outcrops, 1324 trees and bushes. For 200 m and more.
* **ORRA-1116_StoneBridge_RiverPier_LowPyramid**: Low pier of the stone bridge as in the river picture: six-sided nose with battered faces, 1.4 m above the water, under a hollow-sided pyramid of wedge stones. Takes the place of ORRA-1116_StoneBridge_RiverPier; same length, same joints.
* **ORRA-1116_StoneBridge_FloodArch_Wide**: Second arch of the stone bridge, half round, opening 3.6 m wide and 3.4 m high above the water, for the gravel bank beside the river. Goes between ORRA-1116_StoneBridge_RiverPier_LowPyramid and ORRA-1116_StoneBridge_BatteredAbutment.
* **ORRA-1116_StoneBridge_BatteredAbutment_BronzeDoor**: Bank end of the stone bridge as in the river picture: the lower 4 m of the wall lean out by 1.1 m, a sloping coping covers the step, and a round-headed bronze door (1.77 x 1.9 m, closed, part of the mesh) stands in a niche on the -Y side with its sill at z = -4.76. Takes the place of ORRA-1116_StoneBridge_FloodArch_RoundDoor together with ORRA-1116_StoneBridge_FloodArch_Wide.
* **ORRA-1116_StoneBridge_PierPipe_OverParapet**: Green pipe, 34 cm thick, that leaves the pyramid of the low pier, climbs along the face of the bridge and rises past the parapet. Three rusty clamps on wall plates.
* **ORRA-1120_LaneSteps_IronRails_2m45**: Lane steps between two houses, 14 rises of 17.5 cm, 2.45 m up, 1.7 m clear width, with side walls, sloping copings and green iron rails whose ends are rolled over. The two lowest steps reach out on the open side. For the lane beside the bakery front (ORRA-1063).
* **ORRA-1156_RiverStones_LooseSpread4m**: 228 loose round river stones, 6 to 58 cm long, on 4 x 3 m, without a ground sheet: lay it on any shingle, bank or river bed, turn it with the slope. Several of them, turned by odd angles and overlapping, make a shingle bank. Only the nine largest stones have collision.
* **ORRA-1156_RiverBoulder_WaterWorn**: River boulder that the water has worn round, 1.5 m long, 0.70 m high, dark wet band at its foot, moss on the back of its head, five small stones caught beside it. Turn and scale it (0.6 to 1.4) for more of them.
* **ORRA-1156_RiverStones_WaterWornGroup**: Three water-worn stones of 0.5 to 0.9 m with four small ones, lying close together as a river leaves them; wet band at the foot, a little moss. For the edge of the shingle and shallow water.
* **ORRA-1116_StoneBridge_RiverMoss_PierLowPyramid**: Thick moss for the low pyramid pier of the stone bridge (ORRA-1116_StoneBridge_RiverPier_LowPyramid): one closed mat on the courses that the river keeps wet, about 70 cm above the water with a ragged edge, small mats on the pyramid. Put it at the same place, with the same turn and the same scale as the pier. Water line at z = -5.0. Without it the pier is clean.
* **ORRA-1116_StoneBridge_RiverMoss_AbutmentBronzeDoor**: Moss for the battered abutment with the bronze door (ORRA-1116_StoneBridge_BatteredAbutment_BronzeDoor): mat along the foot with a ragged edge, small mats on the wall and on the sloping coping. The door and its niche stay free. Put it at the same place, with the same turn and the same scale as the abutment.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BronzeVerdigris | 1.2 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_FarRock | 40.0 | 1024 px |  |
| M_BM_FarSlope | 32.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintBoneWhite_BoatGreen | 1.0 | 1024 px | 0.065 x 0.187 x 0.167, everywhere |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute_BathBrown | 0.4 | 1024 px | 0.86 x 0.74 x 0.66, everywhere |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TreeCards | picture atlas | 2048 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 22 passed clean, 5 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1406_CabinBoat11m_GreenHull: degenerate_triangles: 248 of 192305 triangles have (near) zero area
* ORRA-1260_PumpHall_RibCoverPlates: pivot: origin is 0.994 m outside the bounds
* ORRA-1116_StoneBridge_PierPipe_OverParapet: pivot: origin is 2.520 m outside the bounds
* ORRA-1116_StoneBridge_RiverMoss_PierLowPyramid: pivot: origin is 2.232 m outside the bounds
* ORRA-1116_StoneBridge_RiverMoss_AbutmentBronzeDoor: pivot: origin is 1.424 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_PaneGlass` is clear glass (translucent in Unreal), `M_BM_LampGlow` an emissive one.
* `M_BM_TreeCards` is **masked and two-sided**: the opacity sits in the alpha channel of `T_BM_TreeCards_BC.png` (clip value 0.33 to 0.4). Switch on *Preserve Coverage* / alpha coverage for its mip maps.
* Cloth, sails and leaves are two-sided and need no opacity mask.
* `M_BM_PaintBoneWhite_BoatGreen`, `M_BM_SackJute_BathBrown`, `M_BM_CopperPipe_SheetBrown` and `M_BM_IronPaintGreen_MainPipe` use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`.
* `M_BM_BronzeVerdigris` is new: the even green bronze of the round-headed door.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The two moss pieces have one more picture each that shows them on their bridge piece. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 27 files, 22 without a remark, 5 with a notice, no failure. Four notices say that the origin lies outside the body (`1260_PumpHall_RibCoverPlates`, `1116_StoneBridge_PierPipe_OverParapet` and the two moss pieces). That is on purpose: they share the origin of the piece they belong to, so that both go to the same place. The fifth: 248 of the 192,305 triangles of the cabin boat have next to no area. One does not see them; they are only waste.
* **Direction of the faces:** 27 of 27 as meant.
* **Faces in the same plane:** one file. On the cabin boat the corners of the brass window frames share a plane in 40 places, at most 2 cm2 each and 84 cm2 in all. Close up they could flicker.
* **Looking in from outside:** 22 of 27 closed. The two moss pieces are open shells (24 % of the view rays); they lie on a wall and need no back. The two far hills (1.4 and 1.8 %) are partly made of flat tree pictures. `1249_CopperMain_Bay4m` (0.7 %) has open pipe ends, where the next length joins.
* **Wrong corners in flat faces:** none in 200 checked. **Grain across the wood:** none in 36 long boards.
* **Overlaps in the layouts:** each of the seven layouts was checked on its collision bodies, with every intended overlap named. No two pieces stand in each other by accident.
* **Heights in the layouts:** `tools/placement/ground_check.py` compares every plant, tree and stone with the ground, in the four layouts that have a ground grid (`farm`, `river`, `gorge`, `street`). It found five pieces that hung in the air or were buried; they were put right. What is left are four boughs that frame a picture and hang free on purpose. `harbour`, `engine` and `pumphall` have no ground grid and were judged on the pictures.
* **Joints:** measured: the quay pieces of `engine` (14 joints) and the pieces of the gorge (60 joints) meet with 0.00 mm between them, and both ends of a copper main length have the same outline to 0.00 mm. The joints between the glasshouse bays were judged on the pictures only.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are still not the concept pictures.** The table in section 7 says where each one differs. There are no people in them; the library has none.
* `1406_CabinBoat11m_GreenHull` has 192,000 triangles and no lighter levels. The cabin is open and furnished, but nothing in it can be opened or picked up.
* `1140_FarHill_RockyScrub260m` and `_RockyRidge380m` are made of flat tree pictures and a coarse slope. Closer than about 120 m one sees that.
* The colours of the layouts were tuned by eye for the strong orange sun of the pictures. With the light of the game they may not be needed: judge the plain materials there first.
* The two moss pieces are thin shells without a back. They only work on their own bridge piece; seen from behind they are open.
* The clear water of the river picture is a stand-in made in Blender. The game needs its own water material.
* Nobody has measured what the layouts cost in the game.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository.
