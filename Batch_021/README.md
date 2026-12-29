# Batch_021 - Harbour: small craft and cargo

Catalog rows **ORRA-0581 to ORRA-0600** (variant V2, compact, for shallow water and small craft) and **ORRA-1081 to ORRA-1100** (variant V3, expanded, cargo scale): 40 assets and
8 companion pieces. They are the small and the large sister of the harbour set `ORRA-0081` to `0100` (Batch_004).

Every one has its own structure and way of working, none is a scaled copy. From row 0593 on, the set also follows the project owner's concept pictures: dark green riveted iron, iron-and-glass halls,
lattice jib crane on a stone pedestal, ball-joint pipe railing, mushroom bollards, brass taps on copper pipe.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbour datum (same as Batch_004)
* z = 0 is the quay and wharf walking surface. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0; the deep quay and the cargo bents reach -7.
* The raft and the cargo float have z = 0 at the waterline: place them at z = -1.6.
* Weed, barnacles and wet bands are placed for these levels. Move tidal pieces sideways, not up or down.

## How the pieces fit
* Straight runs start at x = 0 and go along +X. Water is on -Y, land on +Y (Unreal: water on +Y). Ramps, gangways and slipways fall along +X.
* **Deep quay** `1082` repeats every 6 m. Its face leans 1 in 14 and the foot stands 0.47 m in front of the coping; do not run it straight into the vertical quay `0082`.
* **Cargo wharf** `1081` hangs on the quay face (y = 0) and repeats every 6 m; one `CargoBent` at `bent 1` and `bent 2` of each deck.
* **Cargo bridge and float:** hinge of `1086` on the quay edge, turned by -90 degrees (Unreal +90). The wheels then stand on the deck of `1088` at mean water when the float centre is 15.72 m out from the quay
  edge and turned the same way. For other water levels see the note of `1086`.
* **Boarding plank and raft:** `0586` turned the same way; the raft `0588` with its centre 4.25 m out.
* **Finger jetty** `0581`: turn by -90 degrees with x = 0 on the quay edge, 3 m per piece, one `PoleBent` each.
* **Quay crane** `1093`: pedestal and jib share one pivot. Keep the axis at least 2.4 m from the edge. Turn only the jib. The small davit `0593` works the same way.
* **Transit shed** `1094`: 5 m bays along +X, `TransitEnd` at the first bay and once more turned by 180 degrees at (length, 9, 0). Doors slide on the rail at y = -0.02. There is no floor: the paving runs through.
* **Slip railway** `1089`: next piece at (6, 0, -0.6); change to the tidal piece from z = -1.2 down. The carriage `1090` stands on the rail heads, 78 mm above the ramp, pitched by 5.71 degrees.
* **Hand launch** `0589`: next piece at (3, 0, -0.5); tidal piece from z = -1.0 down.
* **Pipe railing** `1097`: 3 m, repeats exactly; `CargoGate` takes the place of one piece.
* **Mole** `1098`: 8 m per piece, open sea on -Y. The beacon `1096` can stand on the walkway or on a head of its own.

## Sizes
| Row | Small craft (V2) | Cargo (V3) |
|---|---|---|
| 81 Wharf deck | finger jetty 1.4 m wide on raking poles | 6 x 6 m, diagonal planks, cart track, raking piles against the push of ships |
| 82 Quay wall | plank-held low landing, ledge 0.55 m down | 7 m high, leaning face, ladder recess, two fenders |
| 83 Mooring post | slender stake with sliding ring | cluster of seven piles |
| 84 Mooring ring | ring on a tide rod | ring on a chain in a stone pocket |
| 85 Bollard | belaying bar on two knees | twin iron-capped bitts |
| 86 Gangway | boarding plank with roller, 4.1 m | truss bridge 12 m, 2.5 m clear, on wheels |
| 87 Service stair | ladder stair on hooks | broad landing, 14 steps, 4.76 m clear |
| 88 Pontoon | raft on two logs | box float 9 x 4.5 m with hold |
| 89 Slipway | setts and greased half logs, 1.9 m | slip railway, 5.8 m |
| 90 Boat cradle | two-wheel trolley | rail carriage for 11 m boats |
| 91 Net rack | two posts, one net | drying hall 9 m, three nets |
| 92 Winch | log windlass with handspikes | quay capstan for eight |
| 93 Crane | davit, 2.45 m reach | lattice jib crane, 8.4 m reach, 13 m high |
| 94 Storage | tackle store 2.2 x 1.8 m on mushroom stones | arched iron transit shed, 5 x 9 m bays |
| 95 Ferry shelter | wind hood for three | iron-and-glass waiting hall 9 x 4.2 m |
| 96 Sea mark | perch with woven basket | beacon tower, 8.5 m |
| 97 Railing | rope on turned stanchions | iron pipe with ball joints on a stone kerb, gate |
| 98 Breakwater | timber groyne, 4 m | mole with armour stones and crown wall, 8 m |
| 99 Lookout | lashed pole platform | round stone drum with outside stair |
| 100 Fish cleaning | folding board for one | covered row for eight |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0581_WharfDeck_FingerJetty | primary | 3 x 1.44 x 0.23 | 3 x 0 x 0 | 5,138 | 3 | start of the run on the centre line, z = 0 at the plank tops |
| ORRA-0581_WharfDeck_PoleBent | companion | 0.27 x 2.21 x 5.56 | one-off | 11,428 | 2 | on the centre line of the jetty, z = 0 at deck level; feet at -4.6 |
| ORRA-0582_QuayWall_LowLanding | primary | 3 x 1.7 x 4.21 | 3 x 0 x 0 | 15,132 | 5 | start of the run on the water edge of the ledge (y = 0), z = 0 at the walking surface behind it |
| ORRA-0583_MooringPost_BoatStake | primary | 0.41 x 0.38 x 5.25 | one-off | 5,268 | 1 | axis of the stake at quay level; foot at -4.2 (0.16 m off the axis), head at +1.05 |
| ORRA-0584_MooringRing_TideRod | primary | 0.31 x 0.61 x 2.72 | one-off | 3,244 | 1 | on the quay face at the walking level; the rod runs from -2.8 to -0.06 |
| ORRA-0585_TimberBollard_Kevel | primary | 0.94 x 0.54 x 0.4 | one-off | 1,876 | 3 | middle of the base on the deck |
| ORRA-0586_Gangway_BoardingPlank | primary | 4.12 x 0.7 x 2.22 | one-off | 6,836 | 2 | middle of the quay edge, z = 0 at the walking surface; the plank falls along +X |
| ORRA-0587_ServiceStair_QuayLadder | primary | 0.81 x 1.87 x 3.98 | one-off | 4,540 | 1 | on the quay edge, middle of the ladder: y = 0 quay face, z = 0 walking surface |
| ORRA-0588_FloatingPontoon_SkiffRaft | primary | 3.06 x 1.82 x 0.7 | one-off | 19,220 | 3 | centre of the raft, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.27 |
| ORRA-0589_SlipwayRamp_HandLaunch | primary | 3 x 1.91 x 1.18 | 3 x 0 x -0.5 | 21,326 | 3 | upper end on the centre line, z = 0 at the ramp surface; falls 1 in 6 along +X |
| ORRA-0589_SlipwayRamp_HandLaunchTidal | companion | 3 x 2.02 x 1.18 | 3 x 0 x -0.5 | 27,094 | 3 | upper end on the centre line, z = 0 at the ramp surface; falls 1 in 6 along +X |
| ORRA-1081_WharfDeck_CargoTrack6m | primary | 6 x 6 x 1.14 | 6 x 0 x 0 | 8,078 | 4 | shore corner: x = 0 start of the run, y = 0 on the quay face, deck reaches to y = -6, z = 0 at the plank tops |
| ORRA-1081_WharfDeck_CargoBent | companion | 0.63 x 6.72 x 6.62 | one-off | 31,006 | 4 | under the shore edge of the deck (y = 0), z = 0 at deck level; heads at -0.43 between the double cap beams, feet at -7 |
| ORRA-1082_QuayWall_DeepBattered6m | primary | 6 x 2.05 x 7.76 | 6 x 0 x 0 | 61,104 | 5 | start of the run on the quay edge: y = 0 at the wall line, coping 0.05 m in front of it, z = 0 at the walking surface |
| ORRA-1083_MooringPost_Dolphin | primary | 3.03 x 2.95 x 8.72 | one-off | 46,364 | 7 | axis of the middle pile at quay level; feet at -7, spread 1.35 m; middle pile ends at +1.6 |
| ORRA-1084_MooringRing_ChainPocket | primary | 1.5 x 0.57 x 1.91 | one-off | 5,054 | 2 | on the quay face at the walking level; stone panel from -0.5 to -1.7 |
| ORRA-1085_TimberBollard_TwinBitts | primary | 2.5 x 1.25 x 1.06 | one-off | 4,968 | 3 | middle of the base on the deck |
| ORRA-1086_Gangway_CargoBridge12m | primary | 15.01 x 3.16 x 2.24 | one-off | 34,602 | 4 | middle of the quay edge, z = 0 at the walking surface; the bridge falls along +X |
| ORRA-1087_ServiceStair_GrandLanding6m | primary | 6.03 x 5.24 x 4.96 | 6 x 0 x 0 | 54,846 | 21 | start of the run on the quay edge: y = 0 water face, z = 0 at the walking surface; the stair is cut into the land side |
| ORRA-1088_FloatingPontoon_CargoFloat | primary | 9.31 x 5.63 x 2.1 | one-off | 50,158 | 9 | centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.76 |
| ORRA-1089_SlipwayRamp_RailIncline | primary | 6 x 5.81 x 1.96 | 6 x 0 x -0.6 | 42,962 | 5 | upper end on the centre line, z = 0 at the ramp surface; falls 1 in 10 along +X |
| ORRA-1089_SlipwayRamp_RailInclineTidal | companion | 6 x 5.92 x 1.96 | 6 x 0 x -0.6 | 55,282 | 5 | upper end on the centre line, z = 0 at the ramp surface; falls 1 in 10 along +X |
| ORRA-0590_BoatCradle_LaunchTrolley | primary | 2.85 x 1.21 x 0.81 | one-off | 11,724 | 6 | under the axle, z = 0 at grade; drawbar along +X |
| ORRA-0591_NetDryingRack_TwoPost | primary | 2.54 x 1.59 x 2.84 | one-off | 22,488 | 4 | centre, z = 0 at grade; ridge along X |
| ORRA-0592_CargoWinch_LogWindlass | primary | 1.6 x 2.32 x 1.45 | one-off | 6,952 | 3 | centre of the frame, z = 0 at grade; the rope leaves towards -Y |
| ORRA-0593_CraneLatticeFrame_DavitJib | primary | 0.89 x 3.03 x 2.59 | one-off | 37,242 | 3 | slewing axis, z = 0 on the quay (same as the foot); jib towards -Y |
| ORRA-0593_CraneLatticeFrame_DavitFoot | companion | 0.93 x 0.93 x 2.66 | one-off | 1,592 | 2 | slewing axis, z = 0 on the quay |
| ORRA-1090_BoatCradle_RailCarriage | primary | 8.81 x 4.1 x 2.6 | one-off | 38,576 | 16 | centre between the rails, z = 0 at the rail heads; hauling chain at +X (uphill) |
| ORRA-1091_NetDryingRack_DryingHall | primary | 9.68 x 4.06 x 4.69 | one-off | 132,542 | 15 | start of the ridge line on the ground: x = 0..9, centre at y = 0, z = 0 at grade |
| ORRA-1092_CargoWinch_QuayCapstan | primary | 4.33 x 4.52 x 1.3 | one-off | 8,028 | 9 | axis of the drum, z = 0 on the quay; the hawser leaves towards -Y |
| ORRA-1093_CraneLatticeFrame_Pedestal | companion | 3.59 x 3.57 x 3.26 | one-off | 11,408 | 3 | slewing axis, z = 0 on the quay |
| ORRA-1093_CraneLatticeFrame_QuayJib | primary | 2.6 x 10.2 x 10.89 | one-off | 26,772 | 7 | slewing axis, z = 0 on the quay (same as the pedestal); jib towards -Y |
| ORRA-0594_StorageShed_TackleStore | primary | 2.68 x 2.55 x 3.08 | one-off | 17,142 | 3 | centre of the floor, z = 0 on the quay; door on -Y |
| ORRA-0595_FerryShelter_WindHood | primary | 2.52 x 1.35 x 3.41 | one-off | 12,852 | 13 | middle of the open front, z = 0 at paving level; opening on -Y |
| ORRA-0600_FishCleaningStation_FoldingBoard | primary | 1.57 x 0.74 x 1.04 | one-off | 4,184 | 2 | centre, z = 0 on the quay; working side on -Y |
| ORRA-1094_StorageShed_TransitBay | primary | 5 x 9.36 x 6.24 | 5 x 0 x 0 | 92,192 | 22 | front corner of the bay: x = 0 start of the run, front line at y = 0, hall towards +Y, z = 0 on the quay |
| ORRA-1094_StorageShed_TransitDoor | companion | 2.46 x 0.22 x 3.48 | one-off | 3,510 | 1 | lower left corner of the leaf seen from the quay, z = 0 at floor level, back of the boards on y = 0.03 |
| ORRA-1094_StorageShed_TransitEnd | companion | 0.41 x 9 x 6.06 | one-off | 38,716 | 3 | as the bay: front line at y = 0, inner face at x = 0, wall towards -X; mirror or turn by 180 degrees (then shift by the 9 m depth) for the other end |
| ORRA-1095_FerryShelter_IronHall | primary | 9.68 x 5.04 x 4.85 | one-off | 99,462 | 20 | centre of the floor plan, z = 0 on the quay (floor at 0.12); open side on -Y |
| ORRA-1100_FishCleaningStation_CoveredRow | primary | 6.68 x 4 x 3.56 | one-off | 29,548 | 17 | centre, z = 0 on the quay; working sides on -Y and +Y |
| ORRA-0596_NavigationMarker_WithyPerch | primary | 1.9 x 1.76 x 7.04 | one-off | 29,000 | 2 | axis of the pole at quay level (z = 0); foot at -4.8 |
| ORRA-0597_PierRailing_RopeStanchion | primary | 2 x 0.12 x 1.07 | 2 x 0 x 0 | 3,680 | 3 | start of the run on the deck edge (y = 0), rail stands on +Y, z = 0 at the walking surface |
| ORRA-0598_BreakwaterSegment_TimberGroyne | primary | 3.99 x 2.9 x 5.92 | 4 x 0 x 0 | 71,728 | 11 | start of the run on the centre line, z = 0 at quay level; top edge at -0.55, bed at -4 |
| ORRA-0599_ObservationPlatform_CrowsNest | primary | 2.53 x 2.92 x 6.11 | one-off | 42,624 | 9 | centre, z = 0 at grade; ladder on +Y, seaward side on -Y; deck at 3.6 m |
| ORRA-1096_NavigationMarker_BeaconTower | primary | 3.67 x 3.67 x 8.85 | one-off | 30,794 | 13 | axis of the tower, z = 0 on the mole or rock; stones run 0.4 m deeper |
| ORRA-1097_PierRailing_PipeRail3m | primary | 3 x 0.37 x 1.24 | 3 x 0 x 0 | 3,504 | 2 | start of the run on the quay edge (y = 0), kerb on +Y, z = 0 at the walking surface |
| ORRA-1097_PierRailing_CargoGate | companion | 3.01 x 0.41 x 1.54 | 3 x 0 x 0 | 6,336 | 5 | as the railing: start of the run on the quay edge, z = 0 at the walking surface |
| ORRA-1098_BreakwaterSegment_Mole8m | primary | 9.65 x 13.05 x 7.37 | 8 x 0 x 0 | 132,074 | 7 | start of the run on the walkway, z = 0 at quay level; open sea on -Y, harbour on +Y |
| ORRA-1099_ObservationPlatform_StoneDrum | primary | 6.43 x 6.49 x 3.86 | one-off | 28,818 | 39 | axis of the drum, z = 0 at grade; stair starts at +X and rises anticlockwise, seaward bench on -Y; deck at 2.45 m |

### Notes per asset

* **ORRA-0581_WharfDeck_FingerJetty**: Finger jetty for skiffs: 1.4 m wide, two round pole stringers, loose cross planks, low toe rails. Runs straight out from a quay when turned by -90 degrees (Blender) with x = 0 on the quay edge. One WharfDeck_PoleBent at `bent` per module. Too light for carts.
* **ORRA-0581_WharfDeck_PoleBent**: Two raking poles with a lashed cross pole for ORRA-0581. The -Y pole stands 0.95 m above the deck as a mooring stake; turn copies by 180 degrees to change sides. Move it only sideways: weed and barnacles are placed for the tide levels.
* **ORRA-0582_QuayWall_LowLanding**: Low edge for small boats: a stone ledge 0.55 m below the quay and 0.95 m wide to step from, 0.35 m above high water, held by planks behind driven posts instead of a cut-stone wall. Reaches 3 m below the quay; for shallow basins only. The step of 0.55 m is too high to walk up; combine it with ORRA-0587.
* **ORRA-0583_MooringPost_BoatStake**: Slender, slightly leaning stake for skiffs, 0.12 m thick, with a pin and an iron ring that slides with the tide. Push it into mud beside a finger jetty or in open shallow water.
* **ORRA-0584_MooringRing_TideRod**: Mooring ring for small boats that rises and falls with the tide on an iron rod, so that nobody has to tend the line. The three stones bed 0.13 m into the wall. Fits ORRA-0082; not the sloping wall ORRA-1082.
* **ORRA-0585_TimberBollard_Kevel**: Belaying timber for small craft: a turned bar on two knees, 0.94 m long, 0.40 m high. Bolts onto finger jetties and the low quay.
* **ORRA-0586_Gangway_BoardingPlank**: Boarding plank, 4.1 m long and 0.59 m wide, with foot cleats, a rope on one side and a roller at the foot. Falls 1.2 m over 3.9 m (18 degrees). The two hooks rest on the quay edge and the roller stands on the raft ORRA-0588 at mean water; turn the piece about its pivot for other heights.
* **ORRA-0587_ServiceStair_QuayLadder**: Steep stair ladder for small boats, 0.62 m wide, 11 treads with a rise of 0.252 m, 69 degrees. It hangs on two iron hooks over the quay edge and stands off the wall on two struts. The foot is at -2.87, 0.5 m under low water. **For climbing, not for walking:** the character needs a ladder volume here. Fits ORRA-0082 and ORRA-1082.
* **ORRA-0588_FloatingPontoon_SkiffRaft**: Landing raft for one skiff, 2.7 x 1.7 m, on two hewn logs lashed to cross poles. The iron loop at the +X end slides on ORRA-0583. Rough check: 0.34 m3 of timber under water carries about 0.15 t beside its own weight, so one or two people, no cargo.
* **ORRA-0589_SlipwayRamp_HandLaunch**: Upper, mostly dry copy. Hand launch for skiffs, 1.9 m wide: small basalt setts for the feet, greased half logs every 0.5 m for the keel. Place the next module at (3, 0, -0.5); five modules reach -2.5.
* **ORRA-0589_SlipwayRamp_HandLaunchTidal**: Tidal copy with its own stones, weed and a wet surface: use it from z = -1.0 down. Hand launch for skiffs, 1.9 m wide: small basalt setts for the feet, greased half logs every 0.5 m for the keel. Place the next module at (3, 0, -0.5); five modules reach -2.5.
* **ORRA-1081_WharfDeck_CargoTrack6m**: Cargo wharf, 6 x 6 m: 75 mm planks laid diagonally, a cart track of two strap rails (1.0 m between centres) that stand 22 mm proud, and a raised edge timber. Joists run along x on double cap beams 3 m apart. One WharfDeck_CargoBent at each bent point. The diagonal boards are cut at both ends, so pieces meet in a straight joint.
* **ORRA-1081_WharfDeck_CargoBent**: Three piles of 0.37 m, one raking pile against the push of ships, two walings and cross braces. For ORRA-1081.
* **ORRA-1082_QuayWall_DeepBattered6m**: Deep-water quay for cargo boats, 7 m high, face sloping back 1 in 14 so that hulls lie against the two timber fenders. Large stones, 0.42 m coping, a ladder recess with iron rungs and hand hoops in the middle. The foot stands 0.47 m in front of the coping. Do not mix with ORRA-0082 in one straight run without a corner between them.
* **ORRA-1083_MooringPost_Dolphin**: Cluster of seven piles that takes the pull of a cargo boat: outer piles lean in and are held by two iron bands. 1.15 m across at the head, 3.1 m at the foot. Stands free in the water off a cargo wharf.
* **ORRA-1084_MooringRing_ChainPocket**: Ring of 0.41 m on five chain links, anchored in a round stone pocket so that nothing sticks out when a hull rubs along the wall. The panel is 0.40 m deep: it replaces a piece of wall, so set it in front of a gap or let it overlap the wall by 45 mm. Chain and ring are static.
* **ORRA-1085_TimberBollard_TwinBitts**: Pair of 0.34 m bitts on two ground baulks for the lines of cargo boats: iron caps, bands and pins, a heavy line in a figure of eight. 2.5 x 0.9 m on the ground, 1.06 m high. The bolts go through the cap beams of ORRA-1081 at x = 1.5 or 4.5.
* **ORRA-1086_Gangway_CargoBridge12m**: Cargo bridge, 12 m, 2.5 m clear between two timber trusses with iron tie rods; it rolls on two iron wheels. Built for mean water: the wheels stand on the deck of the cargo float ORRA-1088 (0.84 m below the quay), the float centre is 15.7 m from the hinge. The hinged apron falls 1 in 5. For other water levels pitch the actor about its pivot (low water 4.0 degrees further down, high water 3.5 degrees up) and set the float to the water level; the apron tip then stands a few centimetres off the deck.
* **ORRA-1087_ServiceStair_GrandLanding6m**: Broad landing stair, 4.76 m clear, 14 steps of 0.175 x 0.33 m from the quay down to -2.45, just below low water. It takes the place of 6 m of quay wall and needs a gap 5.14 m deep behind the edge. Rings for boats on both cheeks, hand rail in the middle.
* **ORRA-1088_FloatingPontoon_CargoFloat**: Box-built cargo float, 9 x 4.5 m, hull 1.4 m deep with raked ends, planked and tarred. Double bitts at the corners, rope fenders on the water side (-Y), hatch to the hold, two guide rings (0.45 m) on the land side for ORRA-0083 posts. Displaces about 24 t at this draught. The cargo bridge ORRA-1086 comes in along +X at the x- end; its wheels stand at `bridge wheels`.
* **ORRA-1089_SlipwayRamp_RailIncline**: Upper, mostly dry copy. Slip railway for hauling out cargo boats, 5.8 m wide: grooved slabs, two iron rails 2.60 m apart, haulage chain on rollers in a middle channel. The carriage ORRA-1090 runs on it. Place the next module at (6, 0, -0.6); five modules reach -3.0.
* **ORRA-1089_SlipwayRamp_RailInclineTidal**: Tidal copy with its own stones, weed and a wet surface: use it from z = -1.2 down. Slip railway for hauling out cargo boats, 5.8 m wide: grooved slabs, two iron rails 2.60 m apart, haulage chain on rollers in a middle channel. The carriage ORRA-1090 runs on it. Place the next module at (6, 0, -0.6); five modules reach -3.0.
* **ORRA-0590_BoatCradle_LaunchTrolley**: Two-wheel launching trolley for one or two people: plank wheels, drawbar, rope-padded bunks for skiffs up to about 4 m. Rolls on SlipwayRamp_HandLaunch. Static mesh; the wheels are not separate.
* **ORRA-0591_NetDryingRack_TwoPost**: Two-post rack for one net, 2.0 m between the posts, small shake gable. The net is real mesh, bark-tanned brown (tinted rope material). Narrow enough for a backyard or a jetty root.
* **ORRA-0592_CargoWinch_LogWindlass**: Beach windlass: log barrel, two handspikes that are moved from hole to hole, ratchet and pawl. For hauling a skiff up SlipwayRamp_HandLaunch. Static mesh.
* **ORRA-0593_CraneLatticeFrame_DavitJib**: Slewing part of the small quay davit: riveted lattice jib of green painted iron, 2.45 m reach, hand winch, chain with a two-leg sling. Rotate it about Z on the foot. Winch and chain do not move on their own.
* **ORRA-0593_CraneLatticeFrame_DavitFoot**: Fixed foot: two stones and a cast mast with bronze bearing rings. The slewing part ORRA-0593_CraneLatticeFrame_DavitJib uses the same pivot.
* **ORRA-1090_BoatCradle_RailCarriage**: Hauling carriage for boats up to about 11 m and 3 m beam, 2.60 m between the rail centres as on SlipwayRamp_RailIncline. Pitch the actor by -5.71 degrees (1 in 10) on the ramp. Arms stand 1.5 m either side of the keel. Static; for motion move the whole actor along the rails.
* **ORRA-1091_NetDryingRack_DryingHall**: Open drying hall, 9 x 3.2 m, eaves at 2.9 m. Three nets hang from hoisted poles, one tanned; the back is closed by two rails. Nets are real mesh: put a far proxy or an impostor behind 60 m.
* **ORRA-1092_CargoWinch_QuayCapstan**: Quay capstan for eight people, bars at 1.02 m; one bar is missing on purpose, so a lane stays open to walk in. Bars collide, keep 2.3 m clear around the axis. Static; to turn it, split drum and stone ring in the .blend (separate loose parts).
* **ORRA-1093_CraneLatticeFrame_Pedestal**: Stone pedestal of the quay crane, 3.5 m square, top at 2.42 m, with rungs on the +X side and a cast slewing ring. The jib ORRA-1093_CraneLatticeFrame_QuayJib uses the same pivot.
* **ORRA-1093_CraneLatticeFrame_QuayJib**: Slewing part of the cargo crane: riveted lattice jib of 12.5 m at 54 degrees, head 13.1 m above the quay, reach 8.4 m, geared hand winch, counterweight. Rotate it about Z on the pedestal; keep the axis 2.4 m from the quay edge. Thin bars alias at distance: check a far proxy in Unreal.
* **ORRA-0594_StorageShed_TackleStore**: One-person tackle store, 2.2 x 1.8 m, on mushroom stones that keep rats and damp out. Closed, no interior. Oars, floats and a line hang outside.
* **ORRA-0595_FerryShelter_WindHood**: Wind hood for three people at a small landing: half-round boarded back, curved bench, lead half dome on a riveted arch. Turn the open side away from the weather.
* **ORRA-0600_FishCleaningStation_FoldingBoard**: Folding gutting board for one person: crossed legs, raised back with three hooks, lead lip over a zinc pail, bowl and knife. Fish are in the food and wildlife packs.
* **ORRA-1094_StorageShed_TransitBay**: Repeating bay of an arched transit shed, 5 x 9 m, 5.9 m high inside: riveted green ribs at x = 1.25 and 3.75, corrugated roof with two glazed strips, stone and sheet rear wall, loading deck at 1.02 m. The front is open; hang up to two sliding leaves per bay. Close the ends with the glazed end wall. No floor: the quay paving runs through.
* **ORRA-1094_StorageShed_TransitDoor**: Sliding leaf 2.46 x 3.28 m of painted boards on two rollers. In the shed bay set it at x = 0..2.54, y = -0.02; slide along X. One mesh, handles on both sides.
* **ORRA-1094_StorageShed_TransitEnd**: Glazed end wall of the transit shed: ashlar plinth, iron glazing bars, arched head. The pane is one sheet of translucent glass behind the bars.
* **ORRA-1095_FerryShelter_IronHall**: Ferry waiting hall of green cast iron and glass, 9 x 4.2 m: eight columns with arched brackets, barrel roof, glazed back and ends over a dwarf wall, open towards the quay. Two benches, a blank notice board, three lamp housings (no light source inside). Translucent glass: switch Nanite off for the glass section or split it off.
* **ORRA-1100_FishCleaningStation_CoveredRow**: Covered fish-cleaning row for eight people: two rows of sloping stone slabs drain into a lead gutter, a copper main with four brass taps, hook rails, slate roof on three cast columns. Add water, fish and light in the level.
* **ORRA-0596_NavigationMarker_WithyPerch**: Perch for small craft: one crooked pole stiffened by three lashed rakers, a woven basket as the mark. Colour, side and meaning are left open for the harbour rules of the game.
* **ORRA-0597_PierRailing_RopeStanchion**: Light railing for jetties and boat landings: turned iron stanchions with two slack ropes, 2 m module that repeats exactly.
* **ORRA-0598_BreakwaterSegment_TimberGroyne**: Timber groyne that breaks small waves in front of a boat landing: stacked baulks between paired piles, stones at the foot. The top stays 0.35 m above high water. Run it out from the shore, 4 m per piece.
* **ORRA-0599_ObservationPlatform_CrowsNest**: One-person fishers' lookout on four lashed poles, 1.6 x 1.6 m deck at 3.6 m, steep ladder with a gap in the rail. The ladder needs a ladder volume or climbing logic.
* **ORRA-1096_NavigationMarker_BeaconTower**: Beacon tower for the harbour mouth, about 8.5 m: battered drum of curved ashlar, green riveted legs, red slatted day mark, gallery and copper lantern (glass and brass lamp, no light source). Climbing needs a ladder volume in the level; the ladder is on +X.
* **ORRA-1097_PierRailing_PipeRail3m**: Heavy railing for cargo quays and pump halls: 60 mm green iron pipe with ball joints on a stone kerb, 1.15 m high, 3 m module that repeats exactly. The matching opening is PierRailing_CargoGate.
* **ORRA-1097_PierRailing_CargoGate**: Two-leaf gate for a run of PierRailing_PipeRail3m, closed. For an open gate split the leaves in the .blend; hinges are on the vertical axes next to the posts.
* **ORRA-1098_BreakwaterSegment_Mole8m**: Harbour mole, 8 m per piece: armour slope towards the sea, recurved crown wall 2.11 m high, 3.9 m of paved walkway and a quay face with two iron mushroom bollards on the lee side. Stones that cross the seam stick out at the end of a piece and fill the pockets of the next one; close the last piece with a head of rocks or a stair.
* **ORRA-1099_ObservationPlatform_StoneDrum**: Round lookout of curved ashlar, 5.2 m across, deck at 2.45 m, reached by fourteen steps of 175 mm wound round the drum. Green iron railing with an opening at the stair head, curved stone bench facing the sea.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborPaintRed | 1.0 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_Tanned | 0.125 | 512 px | 0.5 x 0.235 x 0.15, everywhere |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 34 passed clean, 15 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0584_MooringRing_TideRod: pivot: origin is 0.060 m outside the bounds
* ORRA-1081_WharfDeck_CargoBent: pivot: origin is 0.550 m outside the bounds
* ORRA-1084_MooringRing_ChainPocket: pivot: origin is 0.500 m outside the bounds
* ORRA-0591_NetDryingRack_TwoPost: texel_density: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies
* ORRA-0593_CraneLatticeFrame_DavitJib: pivot: origin is 0.965 m outside the bounds
* ORRA-1091_NetDryingRack_DryingHall: texel_density: M_BM_RopeFibre: 3.92x the density its 0.125 m tile implies
* ORRA-1093_CraneLatticeFrame_QuayJib: pivot: origin is 2.480 m outside the bounds
* ORRA-0594_StorageShed_TackleStore: texel_density: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies
* ORRA-0600_FishCleaningStation_FoldingBoard: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies
* ORRA-1094_StorageShed_TransitDoor: pivot: origin is 0.050 m outside the bounds
* ORRA-0596_NavigationMarker_WithyPerch: texel_density: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies
* ORRA-0597_PierRailing_RopeStanchion: pivot: origin is 0.018 m outside the bounds
* ORRA-0598_BreakwaterSegment_TimberGroyne: pivot: origin is 0.080 m outside the bounds
* ORRA-0599_ObservationPlatform_CrowsNest: texel_density: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies
* ORRA-1097_PierRailing_PipeRail3m: pivot: origin is 0.015 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons), listed under `two_sided` in the manifest.
* `M_BM_HallGlass` (halls 1094, 1095) and `M_BM_HarborGlass` (lantern 1096) have no textures and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
  In the concept pictures the hall glass is reeded; a fine vertical normal map in that material gives the look.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; water, paving and the ground behind are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** the staircase 1087, the boarding bridge 1086 and the platform 1099 were checked with the walk checker of Tool Q against the finished files, once on the collision hulls and once on the visible mesh: 3 of 3 connect their levels. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 49 of 49 pieces facing outward.
* **Files:** every FBX was imported again into an empty Blender scene. This found double end faces on the deck planks of the transit shed 1094; they were corrected before delivery. Results per piece are in `validation/`.
* **Joints:** the timber groyne 0598 and the cargo deck 1081 meet in a visible straight joint, as cut timber does. They are not seamless and the manifest does not call them so.

## Known weak points
* Nothing here has been seen in Unreal.
* **All moving things are static:** cranes, winches, bridge, float, doors, carriage wheels. The jibs, doors and carriage are separate meshes with usable pivots; ropes and chains are not simulated.
* **Loads are rules of thumb.** Buoyancy, piles and crane were checked roughly for plausible proportions, not calculated.
* **Ladders** (0587, 0599, 1082, 1093, 1096) need a ladder volume or climbing logic. They are not walkable stairs.
* **Triangle counts above 90,000:** 1091 (three real-mesh nets), 1094, 1095 and 1098. They count on Nanite; the two halls carry glass, so they need the split described above.
* **1098:** stones stick out over the end of each piece by up to 0.9 m. The last piece of a run needs a head of rocks.
* **1097 and thin lattice bars** may shimmer in the distance. Check them with temporal anti-aliasing and set a far proxy if needed.
* No water, boats, fish or light sources are included.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1084_MooringRing_ChainPocket`: doubled faces in the pocket removed and its back closed. The back of the block now ends 20 cm nearer to the quay face (total depth 0.57 m instead of 0.77 m); this part lies inside the quay wall. Origin, front, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1092_CargoWinch_QuayCapstan`: on the ribs of the drum, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `1085_TimberBollard_TwinBitts`: the iron caps are closed on the underside. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the bolt of `0590_BoatCradle_LaunchTrolley`, the poles of `0591_NetDryingRack_TwoPost`, the braces of `0593_CraneLatticeFrame_DavitJib`, the winch drums of `0593_CraneLatticeFrame_DavitJib` and `1093_CraneLatticeFrame_QuayJib` (both have an axle now), the ladder of `0599_ObservationPlatform_CrowsNest` (it leans on the edge of the platform now; its top stood 17 cm away from it, and its collision shape follows), the hand rail posts of `0586_Gangway_BoardingPlank` (each stands on an iron foot plate; 29 mm beside the plank before), the ridge board of `0594_StorageShed_TackleStore`, a chock of `1081_WharfDeck_CargoTrack6m`, the pads, braces and springs of `1090_BoatCradle_RailCarriage`, the ridge and rails of `1091_NetDryingRack_DryingHall` (49 mm; its hoists hang on beams with real pulleys now), the gutter board of `1094_StorageShed_TransitBay` (62 mm), roof iron and board of `1095_FerryShelter_IronHall` (15 and 36 mm), gutters, pipe and shelf of `1100_FishCleaningStation_CoveredRow` (22 to 46 mm) and the board of `0600_FishCleaningStation_FoldingBoard`. The weed ribbons on walls, piles and steps grow out of the surface now; their roots hung about 12 mm in front of it (`0581_WharfDeck_PoleBent`, `0582`, `0583`, `0584`, `0587`, `0588`, `0589_SlipwayRamp_HandLaunchTidal`, `0596`, `0598`, `1081_WharfDeck_CargoBent`, `1082`, `1083`, `1084`, `1087`, `1088`, `1089_SlipwayRamp_RailInclineTidal`, `1098`). The boards of `0588_FloatingPontoon_SkiffRaft` lie on two battens (they hung 17 mm above the logs), the hand hoops of `0587_ServiceStair_QuayLadder` stand on their foot plates (11 mm), and the stone over the ladder recess of `1082_QuayWall_DeepBattered6m` is as thick as its neighbours, so one can no longer look through the wall below it. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0581_WharfDeck_PoleBent` 53 mm shorter, `0582_QuayWall_LowLanding` 23 mm less deep, `0583_MooringPost_BoatStake` 38 mm less deep, `0587_ServiceStair_QuayLadder` 6 mm less deep, `0588_FloatingPontoon_SkiffRaft` 3 mm lower, `1089_SlipwayRamp_RailInclineTidal` 3 mm deeper, `1091_NetDryingRack_DryingHall` 55 mm lower, `0594_StorageShed_TackleStore` 11 mm lower, `1095_FerryShelter_IronHall` 17 mm lower, `1100_FishCleaningStation_CoveredRow` 52 mm less deep, `1098_BreakwaterSegment_Mole8m` 29 mm deeper.
