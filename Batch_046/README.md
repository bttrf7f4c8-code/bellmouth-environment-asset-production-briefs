# Batch_046 - Harbour: tide-worn, repaired and quiet-inlet versions

Catalog rows **ORRA-1581 to 1600** (variant V4, tidal or damp abrasion), **ORRA-2081 to 2100** (V5, older and repaired) and **ORRA-2581 to 2600** (V6, sheltered inlet): 60 assets and 1 companion piece.
They belong to the harbour sets `ORRA-0081` to `0100` (Batch_004) and `ORRA-0581` to `0600`, `1081` to `1100` (Batch_021).

**The three versions are three designs, not one mesh in three paints.** The worn set is built for the tide (a landing that floods, a store on piles, a scrubbing grid). The repaired set shows what broke and what replaced it
(spliced piles, a wheelhouse used as a shelter, a derrick with a lengthened jib). The inlet set is small and calm (boathouse, water steps, log boom, lookout in the reeds).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbour datum (same as Batch_004 and Batch_021)
* z = 0 is the quay or bank level. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0. The quiet inlet is shallower: bed at **-2.6**.
* Floating pieces (`1588`, `2088`, `2588`, `2598`) have z = 0 at the waterline: place them at z = -1.6.
* Weed, barnacles and wet bands are placed for these levels. Move tidal pieces sideways, not up or down.

## How the pieces fit
* Straight runs start at x = 0 and go along +X. Water is on -Y, land on +Y (Unreal: water on +Y). Gangways, stairs and slipways fall along +X.
* **Quay walls** `1582` and `2082` have the length, height and end pattern of `0082`: mix all three. The dry-stone bank `2582` is lower and leans back; it does not join them.
* **Half-tide landing** `1581` (deck at -1.25): reach it by the wall steps `1587` (their foot is at x = 2.68) or by the splash gangway `1586` (foot at x = 7.79). It is 0.35 m under water at high tide.
* **Patched wharf** `2081` repeats every 4 m like `0081`; put one `SplicedBent` at `bent 1` and `bent 2` of each deck.
* **Trussed gangway** `2086`: foot on a pontoon at mean water (deck at -1.2). `1588` and `2088` take the place of `0088`, with the same guide collars.
* **Slipways** `1589` and `2089`: next piece at (4, 0, -0.5), like `0089`. **Garden slip** `2589`: next piece at (3, 0, -0.5), like `0589`.
* **Rowing-boat berth** `2588`: two rings slide on posts `2583`; the open side is +X.
* **Boathouse** `2594`: back wall at y = 0 on the bank, 6.3 m out over the water. Leave a gap of 4.6 m in the bank wall.
* **Railings** `1597`, `2097`, `2597`: 2 m modules, posts at 0.5 and 1.5 m.
* **Breach** `1598` and **crib** `2098`: `1598` has the section of `0098` at both ends. Push neighbours 0.3 to 0.6 m into it.
* **Log boom** `2598`: next piece at (6, 0, 0); its chain reaches the eyes of the next one.
* **Net lean-to** `2591` needs a wall behind it. The sheer legs `1593` stand with their feet in the water: hook 3.5 m in front of the quay face.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1581_WharfDeck_HalfTideLanding | primary | 3 x 2.45 x 3.45 | 3 x 0 x 0 | 15,225 | 4 | on the quay edge at the start of the run: y = 0 quay face, z = 0 quay level; the slats lie at -1.25 |
| ORRA-1582_QuayWall_Scoured4m | primary | 4 x 2.27 x 4.1 | 4 x 0 x 0 | 72,122 | 5 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-1583_MooringPost_TideNecked | primary | 0.6 x 0.49 x 6.89 | one-off | 12,360 | 2 | axis of the post at quay level; foot at -6 |
| ORRA-1584_MooringRing_RopeWornEdge | primary | 0.99 x 0.57 x 0.98 | one-off | 8,414 | 2 | on the quay edge, middle of the stone, z = 0 at the walking surface; water on -Y |
| ORRA-1585_TimberBollard_SaltSplit | primary | 0.94 x 0.9 x 1.09 | one-off | 6,424 | 2 | axis of the post at quay level; foot at -0.16 |
| ORRA-1586_Gangway_TidalGrating | primary | 8.11 x 1.47 x 2.34 | one-off | 18,402 | 2 | middle of the quay edge, z = 0 at the walking surface; the gangway falls along +X |
| ORRA-1587_ServiceStair_WornWallSteps | primary | 3.02 x 1.34 x 2.43 | one-off | 29,004 | 8 | on the quay edge at the head of the flight: y = 0 quay face, z = 0 walking surface; the steps fall along +X and stand out 1.02 m over the water (-Y) |
| ORRA-1588_FloatingPontoon_IronTanks | primary | 4 x 3.6 x 1.18 | 4 x 3 x 0 | 30,528 | 3 | centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40 |
| ORRA-1589_SlipwayRamp_WashedOut | primary | 4 x 4.14 x 1.88 | 4 x 0 x -0.5 | 62,044 | 3 | upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X |
| ORRA-1590_BoatCradle_ScrubbingGrid | primary | 6.2 x 4.64 x 4.71 | one-off | 19,836 | 11 | centre of the grid, z = 0 on the beach: set it at low water (-2.4) |
| ORRA-1591_NetDryingRack_WindScreen | primary | 4.3 x 1.85 x 2.84 | 4.2 x 0 x 0 | 76,348 | 9 | centre of the rack, z = 0 at grade; the closed side looks along +Y |
| ORRA-1592_CargoWinch_HoodedCrab | primary | 1.81 x 1.68 x 2.05 | one-off | 19,870 | 6 | centre of the base stone; z = 0 is the winch base, the stone reaches down to -0.40 (set it at quay level -0.10) |
| ORRA-1593_CraneLatticeFrame_SheerLegs | primary | 8.86 x 5.4 x 9.78 | one-off | 33,432 | 9 | on the quay edge (x = 0), z = 0 on the quay; water and hook on +X, anchor stone at -4.5 |
| ORRA-1594_StorageShed_PiledStore | primary | 4.02 x 4.84 x 9.97 | one-off | 66,412 | 24 | on the quay edge, middle of the door: y = 0 is the edge, z = 0 the quay, the hut stands over the water on -Y |
| ORRA-1595_FerryShelter_SprayWall | primary | 4.44 x 2.53 x 2.82 | 4.2 x 0 x 0 | 12,152 | 8 | centre of the floor, z = 0 at grade; open lee side on +Y, the hollow spray wall towards the sea on -Y |
| ORRA-1596_NavigationMarker_TideStaff | primary | 2.17 x 1.94 x 6.81 | one-off | 19,236 | 5 | front of the board at x = 0, z = 0 at quay level; stands in the harbour, read from -Y; bed at -4 |
| ORRA-1597_PierRailing_StoneChain | primary | 2.05 x 0.23 x 1.37 | 2 x 0 x 0 | 10,680 | 3 | start of the run on the quay edge: y = 0 is the edge, the posts stand inside it on +Y, z = 0 at the walking surface |
| ORRA-1598_BreakwaterSegment_Slumped | primary | 9.37 x 12.41 x 6.01 | one-off | 167,144 | 5 | start of the piece on the crest line, z = 0 at quay level; open sea on -Y, harbour on +Y; 8 m along +X |
| ORRA-1599_ObservationPlatform_RockLedge | primary | 8.63 x 5.85 x 3.67 | one-off | 111,872 | 33 | stair-side edge of the top on the centre line, z = 0 at grade; the steps fall along -X, view side is +X |
| ORRA-1600_FishCleaningStation_TideBasins | primary | 3.85 x 1.08 x 1.12 | one-off | 12,840 | 13 | centre, z = 0 at its own foot: stand it on a slip or low ledge at -1.32, then high water (-0.9) fills the basins to 0.42; worker on -Y, water on +Y |
| ORRA-2081_WharfDeck_Patched4m | primary | 3.99 x 4 x 0.58 | 4 x 4 x 0 | 11,820 | 3 | shore corner: x = 0 start of the run, y = 0 on the quay face, deck extends to y = -4, z = 0 at the plank tops |
| ORRA-2081_WharfDeck_SplicedBent | companion | 2.63 x 0.5 x 5.49 | one-off | 11,898 | 3 | middle between the two piles, z = 0 at deck level; heads at -0.51 under the cap beam, feet at -6.0. x runs along the wharf edge like ORRA-0081_TimberWharfDeck_PileBent |
| ORRA-2082_QuayWall_BrickPatched4m | primary | 4 x 1.08 x 4.02 | 4 x 0 x 0 | 38,928 | 1 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-2083_MooringPost_ScarfedHead | primary | 0.65 x 0.55 x 7.1 | one-off | 9,924 | 2 | axis of the post at quay level; foot at -6 |
| ORRA-2084_MooringRing_CrampedStone | primary | 1.05 x 0.57 x 1.33 | one-off | 1,916 | 2 | on the quay face at the walking level; stone from -0.25 to -0.99 |
| ORRA-2085_TimberBollard_IronSleeve | primary | 0.72 x 0.72 x 1.13 | one-off | 6,124 | 3 | axis of the post at quay level; foot at -0.2 |
| ORRA-2086_Gangway_TrussRodRepair | primary | 9.12 x 1.45 x 2.38 | one-off | 22,768 | 4 | middle of the quay edge, z = 0 at the walking surface; the gangway falls along +X |
| ORRA-2087_ServiceStair_TimberOverStone | primary | 4.09 x 1.58 x 4.89 | 4 x 0 x 0 | 15,124 | 24 | x = 0 start of the flight, y = 0 against the quay face, z = 0 quay level; treads fall along +X |
| ORRA-2088_FloatingPontoon_OddFloats | primary | 4 x 3.77 x 1.07 | 4 x 3 x 0 | 31,572 | 3 | centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40 |
| ORRA-2089_SlipwayRamp_Relaid | primary | 4 x 4.02 x 1.87 | 4 x 0 x -0.5 | 53,583 | 3 | upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X |
| ORRA-2090_BoatCradle_KeelBlocksShores | primary | 6.06 x 3.79 x 1.47 | one-off | 11,566 | 9 | middle of the keel line, z = 0 at grade; the keel runs along X |
| ORRA-2091_NetDryingRack_OldSpars | primary | 5.25 x 2.61 x 3.14 | one-off | 63,210 | 7 | centre of the rack, z = 0 at grade; ridge along X |
| ORRA-2092_CargoWinch_RebuiltFrame | primary | 1.81 x 1.85 x 1.34 | one-off | 17,574 | 5 | centre of the base, z = 0 at the winch base; its skids reach down to -0.24 |
| ORRA-2093_CraneLatticeFrame_TimberDerrick | primary | 5.71 x 1.91 x 6.78 | one-off | 22,202 | 6 | axis of the mast, z = 0 on the quay; jib over the water on +X |
| ORRA-2094_StorageShed_MixedRepairs | primary | 5.71 x 5.1 x 4.33 | one-off | 53,498 | 17 | front left corner of the 4 x 4 m plot, z = 0 at grade; gable and doors face the water on -Y |
| ORRA-2095_FerryShelter_OldWheelhouse | primary | 3.24 x 3.07 x 3.33 | one-off | 13,642 | 16 | centre of the plinth, z = 0 at grade; door on +Y, bowed front with the windows towards the water on -Y |
| ORRA-2096_NavigationMarker_ShipsMast | primary | 5.08 x 4.72 x 7.42 | one-off | 26,848 | 5 | axis of the mast, z = 0 at grade (headland, breakwater or quay) |
| ORRA-2097_PierRailing_MixedLengths | primary | 2 x 0.16 x 1.14 | 2 x 0 x 0 | 4,056 | 1 | start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface |
| ORRA-2098_BreakwaterSegment_CribRepair | primary | 4.9 x 6.96 x 4.85 | 4 x 0 x 0 | 110,342 | 3 | start of the run on the centre line, z = 0 at quay level; open sea on -Y; deck at +0.355 |
| ORRA-2099_ObservationPlatform_OldPier | primary | 6.75 x 3.44 x 3.5 | one-off | 22,666 | 24 | axis of the old pier, z = 0 at grade; the stair falls along -X, view side is +X |
| ORRA-2100_FishCleaningStation_HatchTable | primary | 2.43 x 0.99 x 1.77 | one-off | 14,446 | 5 | centre of the table, z = 0 at grade; the worker stands on -Y |
| ORRA-2581_WharfDeck_InletLanding | primary | 3.6 x 2.44 x 4.05 | one-off | 11,658 | 6 | on the bank edge at the start: y = 0 bank face, z = 0 bank level; deck at -0.45 |
| ORRA-2582_QuayWall_DryStoneBank4m | primary | 4 x 2.02 x 2.86 | 4 x 0 x 0 | 33,104 | 5 | start of the run on the bank edge: y = 0 at the wall head, water on -Y, z = 0 at the top of the bank |
| ORRA-2583_MooringPost_PaintedInlet | primary | 0.53 x 0.35 x 4.87 | one-off | 7,112 | 1 | axis of the post at bank level; foot at -3.6 |
| ORRA-2584_MooringRing_StandingStone | primary | 0.81 x 0.64 x 1.09 | one-off | 3,484 | 1 | middle of the stone at ground level; foot at -0.27 |
| ORRA-2585_TimberBollard_SeatStump | primary | 0.84 x 0.84 x 0.57 | one-off | 6,156 | 2 | axis of the stump at ground level; foot at -0.10 |
| ORRA-2586_Gangway_CamberedBridge | primary | 5.02 x 1.56 x 1.75 | 5 x 0 x 0 | 16,970 | 18 | middle of the bank edge, z = 0 at the walking surface; the bridge runs along +X, both ends level |
| ORRA-2587_ServiceStair_WaterSteps | primary | 2.88 x 3.46 x 4.18 | one-off | 24,624 | 16 | on the bank edge at the left end: x from 0 to 2.4, y = 0 bank face, z = 0 bank level; the steps fall towards the water (-Y) |
| ORRA-2588_FloatingPontoon_RowboatDock | primary | 4.27 x 3.5 x 1.14 | one-off | 25,926 | 3 | centre of the dock, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.28; the boat comes in from +X |
| ORRA-2589_SlipwayRamp_LogRollers | primary | 3 x 1.93 x 0.99 | 3 x 0 x -0.5 | 6,716 | 2 | upper end on the centre line, z = 0 at the bank level; the slip falls 1:6 along +X |
| ORRA-2590_BoatCradle_TwoTierRack | primary | 3.18 x 2.68 x 2.82 | one-off | 24,148 | 9 | centre of the rack, z = 0 at grade; the boats lie along X |
| ORRA-2591_NetDryingRack_LeanTo | primary | 2.99 x 1.61 x 2.92 | one-off | 29,238 | 5 | on the wall line at the left end: y = 0 is the wall face, z = 0 at grade, the roof falls towards -Y |
| ORRA-2592_CargoWinch_PostWinch | primary | 0.87 x 2.38 x 1.65 | one-off | 5,658 | 3 | axis of the post at ground level; foot at -0.55, the rope leaves towards -Y |
| ORRA-2593_CraneLatticeFrame_SlipGantry | primary | 2.76 x 3.57 x 3.35 | one-off | 26,396 | 10 | centre between the four columns, z = 0 at grade; the boat passes along X |
| ORRA-2594_StorageShed_Boathouse | primary | 4.64 x 8.41 x 7.29 | one-off | 121,670 | 17 | middle of the land side: y = 0 is the back wall, z = 0 at grade; the boat goes out on -Y |
| ORRA-2595_FerryShelter_CallPavilion | primary | 4.42 x 3.85 x 4.72 | one-off | 28,164 | 21 | centre of the hexagon, z = 0 at grade; way in on -Y and +Y, the bell hangs in the -Y opening |
| ORRA-2596_NavigationMarker_InletLantern | primary | 1 x 0.93 x 5.6 | one-off | 7,635 | 3 | axis of the post; z = 0 at quay or bank level, bed of the inlet at -2.6, foot at -3.2; front on -Y |
| ORRA-2597_PierRailing_BenchRail | primary | 2 x 0.61 x 1.07 | 2 x 0 x 0 | 3,180 | 2 | start of the run on the deck edge: y = 0 is the edge, z = 0 at the walking surface; the seat faces the land on +Y |
| ORRA-2598_BreakwaterSegment_LogBoom | primary | 6.19 x 1.28 x 1.45 | 6 x 0 x 0 | 22,298 | 3 | start of the run, z = 0 at the WATERLINE (place at -1.6 for mean water); waves come from -Y |
| ORRA-2599_ObservationPlatform_ReedLookout | primary | 4.98 x 3.78 x 3.51 | one-off | 50,980 | 20 | centre of the deck, z = 0 at the bank; steps on -X, open view towards +X and -Y; piles reach -1.5 into the reed bed |
| ORRA-2600_FishCleaningStation_GabledSink | primary | 2.49 x 2.18 x 3.01 | one-off | 13,606 | 10 | centre, z = 0 on the paving; the worker stands on -Y |

### Notes per asset

* **ORRA-1581_WharfDeck_HalfTideLanding**: Half-tide landing, 3 x 2.4 m, 1.25 m below the quay: dry at mean water, 0.35 m under at high water. Open slats let the swell through, two flat bars hold them down, one slat is gone. Piles are eaten thin at the low tide line. Hang it on ORRA-0082; reach it by ORRA-1587 or ORRA-0587.
* **ORRA-1582_QuayWall_Scoured4m**: Quay wall after many winters: joints washed deep, stones missing at the foot and one higher up, rubble filling in the gaps, fallen blocks on the bed, one coping stone crept 45 mm forward and cut by ropes. Same length, height and end pattern as ORRA-0082, so the two alternate freely.
* **ORRA-1583_MooringPost_TideNecked**: Old driven post, 0.34 m thick at the head and half of that at mean water, where the sea has eaten it. One band holds, the other has slipped. Weak by its look: use it for small boats or as an abandoned post.
* **ORRA-1584_MooringRing_RopeWornEdge**: Edge stone with five rope grooves up to 50 mm deep, and below it a ring worn thin where it hangs in its wasted staple. Two empty sockets show an older fitting. The upper stone replaces a coping stone or beds into ORRA-0082 (then shift it 15 mm forward).
* **ORRA-1585_TimberBollard_SaltSplit**: Salt-dried bollard, 0.88 m high, split at the head and held by a hoop, a wedge and a rope binding. Leans 3 degrees in a ring of loose setts. Keep the axis at least 0.5 m from the quay edge.
* **ORRA-1586_Gangway_TidalGrating**: Gangway of 8 m whose lower 3 m lie in the splash of high water: iron grating there instead of planks, iron cheek plates, one stanchion rusted through, the last one bent. The iron roller stands on the half-tide landing ORRA-1581 (-1.25). Falls 7 degrees, 1.1 m clear, rope on one side.
* **ORRA-1587_ServiceStair_WornWallSteps**: Stone steps that stand out of the quay wall, trodden hollow by up to 36 mm, each on a corbel, with a slack chain on iron posts. Seven steps of 0.179 x 0.33 m from the quay to -1.25, the level of the half-tide landing ORRA-1581. The stones bed 0.24 m into ORRA-0082 or ORRA-1582. The lower three are under water at high tide.
* **ORRA-1588_FloatingPontoon_IronTanks**: Pontoon on two riveted iron tanks, rusted and overgrown along the waterline, with an open slatted deck. Same size, deck height and guide collars as ORRA-0088, so either can take the other's place. Rough check: the tanks displace about 1.2 t at this draught.
* **ORRA-1589_SlipwayRamp_WashedOut**: Slipway piece with a washed-out hole of about 2 x 1.5 m: gravel, cobbles and loosened slabs lie up to 0.16 m below the paving. The rest is worn almost smooth. Same size, fall and ends as ORRA-0089. The collision surface stays flat, so nobody trips; a cart wheel would.
* **ORRA-1590_BoatCradle_ScrubbingGrid**: Scrubbing grid: at high tide a boat floats over it and is tied to the two posts, at low tide it sits on the timbers and its bottom can be cleaned. For boats of 6 to 9 m, keel 0.5 m above the beach. Posts lean on struts, one crossbeam has broken off shorter.
* **ORRA-1591_NetDryingRack_WindScreen**: Net rack for an exposed shore: three stone stubs, posts strapped to them with iron, a shingled screen on the weather side with some shingles gone. Two poles, two nets of real mesh, one bark-tanned. Turn the closed side to the wind.
* **ORRA-1592_CargoWinch_HoodedCrab**: Cast hand winch under a copper hood that keeps the spray off, rust running from the feet onto its stone. 52:13 gears with meshing teeth, ratchet, two cranks a half turn apart. The edge of the hood is 1.3 m above the base: people of normal height stoop to it or stand beside it. One static mesh.
* **ORRA-1593_CraneLatticeFrame_SheerLegs**: Fixed sheer legs over the berth: two riveted lattice legs that stand on stone footings in the water, a stiff lattice stay back to an anchor stone on the quay. Head 5.6 m above the quay, hook 3.5 m in front of the quay face. The footings are dry only at low tide. Lead block for a winch at x = -3 (ORRA-0092 or ORRA-1592).
* **ORRA-1594_StorageShed_PiledStore**: Net store on six piles in the tideway, 3.2 x 3.2 m, 0.35 m off the quay. The piles are eaten thin between the tide marks, the lower ends of the wall boards are gone ragged. Door from the quay, hatch to the water with a hoist and a ladder down to low water. Floor 0.12 m above the quay. Climbing the ladder needs game logic.
* **ORRA-1595_FerryShelter_SprayWall**: Stone shelter for exposed quays. The wall towards the sea is hollowed like a wave wall and throws spray back, two brass-framed slots at eye height of a seated person look out over the water. Stone slab roof, bench for five. Head room 2.1 m under the beam.
* **ORRA-1596_NavigationMarker_TideStaff**: Tide gauge for the harbour entrance. The board shows quarter metres, brass bars count the half metres above low water, three long bars mark low, mean and high water (-2.4, -1.6, -0.9). A copper float lifts a red pointer on the upper board; it is set at mean water and part of the mesh. No letters or figures.
* **ORRA-1597_PierRailing_StoneChain**: Stone posts worn thin by spray, with two hanging chains leaded into them. Post spacing 1 m stays the same along a run of 2 m pieces and the chains run through the seam. Posts reach 0.32 m into the paving. The chain sags to 0.79 m, so it marks an edge more than it stops a fall: use ORRA-0097 where people crowd.
* **ORRA-1598_BreakwaterSegment_Slumped**: Breach in the rock breakwater: over about 4 m the crest has slumped to -1.7, so the gap is dry only below mean water, and the blocks lie fanned out on the harbour side. Same cross section as ORRA-0098 at both ends; push neighbours 0.3 to 0.6 m into it, the blocks do not interlock like a repeated 0098. Rough walking, no path.
* **ORRA-1599_ObservationPlatform_RockLedge**: Natural lookout on a ledge of layered limestone: twelve steps cut into the rock and hollow from use, iron stanchions with two ropes, a copper sighting dial without letters. Top 2.1 m above grade, about 3.6 m across. The foot is wet and mossy as if spray reaches it. Sink it a little into the terrain and hide the foot with loose stones.
* **ORRA-1600_FishCleaningStation_TideBasins**: Two stone keep basins filled by the tide with a gutting slab between them. Sluice boards slide in iron guides: the right one is drawn up, the left one is down. The outside is weed up to the water mark. No water mesh: add a plane at z = 0.42 in each basin (0.95 x 0.71 m).
* **ORRA-2081_WharfDeck_Patched4m**: Wharf deck, 4 x 4 m on the grid of ORRA-0081, after decades of repairs: fresh planks between grey ones, a patch let in over a hole, an iron plate, new joists bolted to old ones, two riveted beams beside the old cap beam. Put WharfDeck_SplicedBent at both bent points.
* **ORRA-2081_WharfDeck_SplicedBent**: Two piles whose heads were replaced and joined by long bolted laps, one of them with fresh timber, an iron pile set beside the weaker one, and one new brace. For ORRA-2081; fits ORRA-0081 as well.
* **ORRA-2082_QuayWall_BrickPatched4m**: Quay wall with a brick patch 1.44 m wide, sharp new stones between worn ones, three wall anchors, two baulks in place of a lost coping stone and a drain. Same length, height and end pattern as ORRA-0082 and ORRA-1582.
* **ORRA-2083_MooringPost_ScarfedHead**: Mooring post with a new head: the pale upper length is joined to the old pile by a lap of 1.1 m with four iron bands. New cross pin, copper cap. Same thickness as ORRA-0083, so it fits the same guide collars above the splice only.
* **ORRA-2084_MooringRing_CrampedStone**: Cracked ring stone, held together by two leaded cramps. The stub of the old staple was sawn off; a new ring hangs beside it on a bolted cross plate. Stands 20 mm proud and beds 0.34 m into any quay wall.
* **ORRA-2085_TimberBollard_IronSleeve**: Old bollard whose foot had rotted: it now stands in a riveted iron sleeve with a bolted flange, tightened with oak wedges. 0.93 m high, sleeve 0.43 m. Keep the axis at least 0.45 m from the quay edge.
* **ORRA-2086_Gangway_TrussRodRepair**: Gangway of 9 m kept in use: one string has a new middle piece with iron fish plates, truss rods with turnbuckles underneath, fresh planks between grey ones, an iron sheet over a hole, a timber rail on one side and a pipe rail on the other. The roller stands on the pontoon ORRA-0088, 1588 or 2088 at mean water (deck -1.2); pitch the actor for other levels.
* **ORRA-2087_ServiceStair_TimberOverStone**: A new timber flight stands on posts over the broken stone stair it replaces. Eight steps of 0.175 x 0.28 m, 1.2 m clear, landing 1.7 m long at -1.40: the levels of ORRA-0087. The quay side is open. Old blocks reach down to -4.
* **ORRA-2088_FloatingPontoon_OddFloats**: Pontoon kept afloat with whatever was at hand: two casks, an iron drum, a bundle of logs. Fresh planks and joist, half of the edge timber renewed, one cleat replaced by a timber bar. Same size, deck height and guide collars as ORRA-0088.
* **ORRA-2089_SlipwayRamp_Relaid**: Slipway piece relaid on one side: new grooved slabs there, old uneven setts on the other, two iron strips on timber for boat keels between them, baulks in place of one lost curb. Same size, fall and ends as ORRA-0089. The strips stand 8 mm proud and lie 0.62 m apart, 0.22 m off the centre line.
* **ORRA-2090_BoatCradle_KeelBlocksShores**: Five stacks of keel blocks, 1.2 m apart, patched with fresh timber and one stone, and four loose props with rope-wrapped pads. Carries a boat of 5 to 8 m, keel at 0.58 m, bilge at about 1.4 m height and 1 m off the centre. The props belong to the mesh.
* **ORRA-2091_NetDryingRack_OldSpars**: Net rack built from an old ship's spars: the mast is the ridge and still carries its bands, rings and a cleat, two yards hang under it on ropes. Roof patched from shingles, boards and corrugated sheet; one leg is new. Head room under the yards 1.9 m, so people stoop at the nets.
* **ORRA-2092_CargoWinch_RebuiltFrame**: Hand winch in its second life: the casting on one side broke and was replaced by an oak frame with bolted bearings, the drum is new too. Same gears and cranks as ORRA-1592, on two skids, held down with stones. One static mesh.
* **ORRA-2093_CraneLatticeFrame_TimberDerrick**: Old derrick with a green lattice mast 6.4 m high; the jib broke and was lengthened with two fresh planks bolted to the old butt. Hook 4.7 m from the mast. The winch sits on the mast, cranks at 1.0 m on both sides. Fixed jib, one static mesh.
* **ORRA-2094_StorageShed_MixedRepairs**: The net shed of ORRA-0094 after many winters: boards of four ages, corrugated patches on two walls, a roof of clay tiles, shingles, sheet iron and planks, one new door leaf and two raking props. Same 4 x 4 m plot, but the props need another 1.3 m on +X. Real interior with a shelf, casks and spars.
* **ORRA-2095_FerryShelter_OldWheelhouse**: An old wheelhouse, taken off its boat and set on a stone plinth as a ferry shelter. Two benches inside, seats for six, door opening without a door. One window boarded up, one pane missing, one front panel in new wood. Portholes, cowl vent and lamp are the original fittings. Floor at 0.30 m with one stone step; head room 2.1 m inside, 2.06 m in the door.
* **ORRA-2096_NavigationMarker_ShipsMast**: Daymark made from an old ship's mast in a dry stone cairn. Cone below, ball above: a shape made for this world, not a real navigation code. The cracked foot is held by three new timbers and iron bands, one slat of the cone is missing and one is unpainted. Three rope stays reach 2.8 m out. 7.2 m high.
* **ORRA-2097_PierRailing_MixedLengths**: A railing that has been mended with what was there: green pipe on the first metre, squared timber on the second, iron sockets between them. 2 m module, rail at 1.02 m, posts at 0.5 and 1.5 m like ORRA-0097. The change repeats every 2 m; mix it with ORRA-0097.
* **ORRA-2098_BreakwaterSegment_CribRepair**: Timber crib filled with stone, used to close a gap in the old breakwater. The upper logs are new, the lower ones are dark and overgrown. Plank path 3 m wide on top at +0.355: a step up from the quay. 4 m module; put it into the breach of ORRA-1598 or between two pieces of ORRA-0098. No railing.
* **ORRA-2099_ObservationPlatform_OldPier**: Lookout on the stump of an old round pier: eight-sided deck on brackets, new timber next to old, 2.28 m above grade, 3.4 m across the flats. Stair with 12 risers of 0.19 m along -X. Rail 1.05 m. Head room under the brackets 1.4 m, so nobody walks under it.
* **ORRA-2100_FishCleaningStation_HatchTable**: Gutting table made from an old ship's hatch on two barrels, half of it covered with copper sheet that drains into a pail. Shelf and hooks behind on one old and one new post. Knife, brush box and pail are part of the mesh.
* **ORRA-2581_WharfDeck_InletLanding**: Small landing for a calm inlet, 3.6 x 2.2 m, one step (0.45 m) below the bank and 0.45 m above high water. Cut corners with a mitred border plank, two turned posts for the lines, a low step on iron brackets for getting into a boat. Poles reach -3.5; bed of the inlet at -2.6.
* **ORRA-2582_QuayWall_DryStoneBank4m**: Dry-stone bank for a calm inlet, 4 m long and 2.7 m high, leaning back 1 in 6, with a mossy earth edge. Four through stones, 0.4 m apart in height, let a person climb down to a boat (a climb, not a stair for walking). Bed of the inlet at -2.6.
* **ORRA-2583_MooringPost_PaintedInlet**: Slender painted post for a garden landing: deep green with a cream band and a turned head, two brass rings, a bracket for a small lantern (0.33 m from the axis). The colours carry no signal meaning. 0.16 m thick.
* **ORRA-2584_MooringRing_StandingStone**: Small standing stone on the bank with a brass mooring ring, for rowing boats in a calm inlet. 0.8 m high, foot 0.27 m deep in the ground.
* **ORRA-2585_TimberBollard_SeatStump**: Wide, low stump that serves as bollard and seat (0.455 m high), with rope handles, on a round of flat stones. For small boats.
* **ORRA-2586_Gangway_CamberedBridge**: Arched footbridge, 5 m span, 1.24 m clear, rising 0.42 m in the middle, with crossed laths under the hand rail. Leads over a narrow inlet or to a landing at the same height; ends rest on bearer timbers 0.36 m deep. Steepest 19 degrees at the ends.
* **ORRA-2587_ServiceStair_WaterSteps**: Broad timber steps down into a calm inlet, 2.4 m wide, ten steps of 0.17 x 0.33 m to -1.70, just under mean water. Six turned posts with rope on both sides. The lower five are under water at high tide. Set posts reach -3.4.
* **ORRA-2588_FloatingPontoon_RowboatDock**: Floating berth for one rowing boat, open towards +X, 1.76 m wide and 3 m deep inside, with a soft rope edge. Arms 0.85 m wide. Two rings at the bank side slide on ORRA-0583 or ORRA-2583 posts (0.19 m clear). For calm water: the deck is only 0.28 m above it.
* **ORRA-2589_SlipwayRamp_LogRollers**: Garden slip for a rowing boat: five turned rollers on iron pins between two timbers, a gravel bed with field stones along both sides. Same length, fall and width as ORRA-0589, so the two can follow each other. The rollers are part of the mesh and do not turn.
* **ORRA-2590_BoatCradle_TwoTierRack**: Rack for two rowing boats of up to 1.6 m beam, one above the other, under a small shingled roof. Rope-padded arms at 0.46 and 1.24 m, a pair of oars on pegs at the back. The boats are not included.
* **ORRA-2591_NetDryingRack_LeanTo**: Lean-to against a house or boathouse wall, 2.7 m wide, slate roof, one net on a hoisted pole, peg board with floats and line, a bench at 0.45 m. Needs a wall behind it: the back is open. Head room at the front beam 1.98 m.
* **ORRA-2592_CargoWinch_PostWinch**: Small cast winch on an oak post with a back strut, for pulling a rowing boat up ORRA-2589. Drum 0.11 m, ratchet, one crank at 0.74 m height. The rope ends in a small hook in the air: bring the end to the boat or cut it off in the .blend.
* **ORRA-2593_CraneLatticeFrame_SlipGantry**: Small lifting frame for a boathouse slip: four cast columns with arched brackets, a runway beam 2.7 m long and a chain hoist, all in green iron. 2.8 m clear between the columns, 2.2 m under the brackets at the side, hook at 1.2 m. The trolley is part of the mesh.
* **ORRA-2594_StorageShed_Boathouse**: Boathouse for one boat of up to 5.3 x 2.2 m on a quiet shore: stone side walls down to the shallow bed at -2.6, green boarded walls, slate roof, land door, double water doors with slatted feet. Inside a plank slip from -0.05 to -1.7 m and a side walkway at z = 0. High water (-0.9) reaches 3 m into the slip. Boat not included; ORRA-2589 fits as the slip outside.
* **ORRA-2595_FerryShelter_CallPavilion**: Six-sided waiting pavilion where the ferry is called with a bell: green cast columns with arched brackets, slate roof, benches on four sides for eight people. The brass bell hangs in the opening to the water, 2.0 m above the floor; walk past it or stoop. Floor 0.14 m above grade: one low step. The bell is part of the mesh.
* **ORRA-2596_NavigationMarker_InletLantern**: Small light for a quiet inlet: post with foot pegs, a green leading board with a pale stripe and a hanging lantern with a ribbed glass. The light itself has to be added in Unreal at the 'lamp' connection. Two of them in line show the channel; the stripe is a shape made for this world.
* **ORRA-2597_PierRailing_BenchRail**: Railing and bench in one for quiet landings: people sit with their backs to the water. Seat 0.46 m high and 0.45 m deep, rail 1.07 m with a broad cap. 2 m module, takes 0.62 m of the deck. Joins ORRA-0097 at the ends: the rail line is the same, the seat just stops.
* **ORRA-2598_BreakwaterSegment_LogBoom**: Floating log boom that calms the water of a small inlet: three logs, a plank path 0.37 m wide, boards hanging 0.8 m into the water. Chained end to end every 6 m; the chain on the +X end reaches the eyes of the next piece. Anchor chain in the middle hangs to about -1.0 below the water; let it run into the bed. All one static mesh: rocking needs an animation in Unreal.
* **ORRA-2599_ObservationPlatform_ReedLookout**: Low lookout at the edge of a reed bed: eight-sided deck 3.8 m across at 0.54 m, boards laid in wedges, screens of tied reed against the wind, two benches, open railing on the three sides with the view. Steps of 0.18 m.
* **ORRA-2600_FishCleaningStation_GabledSink**: Stone sink and slate worktop for a family landing, under a small gabled shake roof. Brass tap with a cross wheel on a copper pipe, waste pipe out at the back. Eaves at 1.95 m on the working side: the worker stands in front, not under the ridge.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborPaintRed | 1.0 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborTimberBleached_Reed | 2.0 | 2048 px | 1.28 x 1.08 x 0.7, everywhere |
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
| M_BM_TimberWeathered_Fresh | 2.0 | 2048 px | 1.3 x 1.14 x 0.92, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 46 passed clean, 15 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1581_WharfDeck_HalfTideLanding: pivot: origin is 1.149 m outside the bounds
* ORRA-1591_NetDryingRack_WindScreen: texel_density: M_BM_RopeFibre: 4.1x the density its 0.125 m tile implies
* ORRA-1594_StorageShed_PiledStore: texel_density: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies
* ORRA-1597_PierRailing_StoneChain: pivot: origin is 0.049 m outside the bounds
* ORRA-2081_WharfDeck_SplicedBent: pivot: origin is 0.513 m outside the bounds
* ORRA-2084_MooringRing_CrampedStone: pivot: origin is 0.245 m outside the bounds
* ORRA-2091_NetDryingRack_OldSpars: texel_density: M_BM_RopeFibre: 4.05x the density its 0.125 m tile implies
* ORRA-2097_PierRailing_MixedLengths: pivot: origin is 0.020 m outside the bounds
* ORRA-2097_PierRailing_MixedLengths: texel_density: M_BM_RopeFibre: 2.21x the density its 0.125 m tile implies
* ORRA-2100_FishCleaningStation_HatchTable: texel_density: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies
* ORRA-2591_NetDryingRack_LeanTo: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-2592_CargoWinch_PostWinch: texel_density: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies
* ORRA-2594_StorageShed_Boathouse: texel_density: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies
* ORRA-2595_FerryShelter_CallPavilion: texel_density: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies
* ORRA-2596_NavigationMarker_InletLantern: texel_density: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies
* ORRA-2599_ObservationPlatform_ReedLookout: texel_density: M_BM_RopeFibre: 3.22x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons), listed under `two_sided` in the manifest.
* The glass materials (`M_BM_HallGlass`) have no textures and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* The tide basins `1600` have no water mesh: add a plane at z = 0.42 in each basin.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points. Water, paving, ground, reeds and the green rowing boats are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** 18 of 18 pieces with walkable floors have no unreachable floor (body 0.36 m radius, 1.92 m tall). This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 61 of 61 pieces facing outward.
* **Files:** every FBX was imported again into an empty Blender scene: 61 files, no failure; 15 files carry a notice (texture finer or coarser than the nominal tile on a small part (11), pivot outside the body, on purpose (5)). Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** a wedge on the bollard 1585, the chocks under the water steps 2587 and the bell of the pavilion 2595 were inside out; the clay tiles of the shed 2094 had no boards
  under them, so their backs could be seen from inside. The patched wharf 2081 meets its neighbour in a visible straight joint, as cut planks do; the manifest does not call it seamless.

## Known weak points
* Nothing here has been seen in Unreal.
* **All moving things are static:** cranes, winches, gangways, floats, sluice boards, doors, the bell and the float of the tide gauge. Ropes and chains are not simulated.
* **Loads are rules of thumb.** Buoyancy, piles and cranes were checked roughly for plausible proportions, not calculated.
* **Climbs, not stairs:** the ladder of `1594`, the through stones of `2582` and the pegs of `2596` need climbing logic.
* **Triangle counts above 100,000:** `1598_BreakwaterSegment_Slumped` 167,144, `2594_StorageShed_Boathouse` 121,670, `1599_ObservationPlatform_RockLedge` 111,872, `2098_BreakwaterSegment_CribRepair` 110,342. They count on Nanite.
* **Thin parts** (reed screens of 2599, net meshes, chains) may shimmer in the distance. Check them with temporal anti-aliasing.
* **Low head room** is noted per piece in the manifest: 1.3 m under the hood of `1592` and 1.9 m under the yards of `2091`.
* The tide staff, cone, ball and stripes are shapes made for this world. They are not real navigation codes and carry no letters or figures.
* No water, boats, fish or light sources are included.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1588_FloatingPontoon_IronTanks`: the outer iron bands now sit on the tanks; before, they stood out over the tapering ends. `1590_BoatCradle_ScrubbingGrid`: the bolts now have a washer and a shank; before, some of them hung a little above the worn beam. Origin, size, connection points, collision and material names are unchanged.
