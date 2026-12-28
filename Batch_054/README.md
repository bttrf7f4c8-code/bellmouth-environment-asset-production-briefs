# Batch_054 - Water and town utilities: roofed, coastal and repaired

Catalog rows **ORRA-1741 to 1760** (variant V4, covered wet-weather installation), **ORRA-2241 to 2260** (variant V5, coastal weathered installation) and **ORRA-2741 to 2760** (variant V6, maintained
older installation with replacement panels): 60 assets, 74 meshes with their moving and end pieces. They belong to the utilities `ORRA-0241` to `0260` (Batch_010) and their small and large sisters (Batch_023).

No piece is a re-coloured copy of an earlier one: the roofed pieces have their own houses, hoods and cases, the coastal ones another way of building (stone, staves, sailcloth, rope, a low outline), and the old ones their own
design plus a repair that is modelled, not painted: new slabs with cramps, spliced posts, staples, sleeves, a rebuilt corner, odd blades.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## How the pieces fit
* z = 0 is grade or floor, fronts face -Y (Unreal +Y). Wall pieces have their back on y = 0. Wall lanterns are hung with z = 0 at 2.2 m or more.
* **Town main:** `1747` to `1749`, `2247` to `2249` and `2747` to `2749` have the axis of the pipe on y = 0, z = 0 and the flanges of `ORRA-0247` to `0249`, so all twelve can be mixed in one line. Straight pieces are 2 m, valves
  1 m, bends end at (0.30, 0.30) towards +Y. Set them at this height above the ground: cased 0.245 m, stave pipe 0.30 m, mended 0.21 m, or bury the feet.
* **Gutters:** `1751` (lead-lined, with settling box) and `2251` (dugout log, with end spout) are 2 m modules with sections of their own; `2751` has the section of `ORRA-0251` and mixes with it. In all of them the eaves board is 0.13 m behind the axis.
* **Moving parts** are separate meshes with the pivot on their axis; the manifest gives the seat:

| Fixed mesh | Moving mesh | Seat (x, y, z in metres, Blender) | Turns about |
|---|---|---|---|
| `PumpShelter_LeanTo` | `PumpShelter_Lever` | 0.12, 0.181, 1.30 | X |
| `QuayPump_StoneJacket` | `QuayPump_Lever` | 0, 0.155, 1.46 | X |
| `BoardedPump_NewCheeks` | `BoardedPump_Lever` | 0, 0.20, 1.46 | X |
| `QuayTank_HoseArm` | `QuayTank_Arm` | 0, -0.98, 2.62 | Z |
| `ShroudRotor_GableHood` | `ShroudRotor_Fan` | 0, -0.30, 0 | Y |
| `ReefedRotor_WallSpar` | `ReefedRotor_Sails` | 0, -0.62, 0 | Y |
| `OddBladeRotor_Yoke` | `OddBladeRotor_Wheel` | 0, -0.42, 0 | Y |
| `WindTurret_LouvredHouse` | `WindTurret_Drum` | 0, 0, 2.552 | Z |
| `DrumTurbine_StoneBase` | `DrumTurbine_Rotor` | 0, 0, 2.06 | Z |
| `PostMill_NewWeatherboards` | `PostMill_Sails` | 0, -1.62, 4.62 | Y |
| `SwingBin_CopperHood` | `SwingBin_Flap` | 0, -0.281, 0.998 | X |
| `SeaOutfall_FlapGate` | `SeaOutfall_Flap` | 0, -0.36, 0.86 | X |

  In Unreal the y value changes its sign, and so does the direction of a yaw.
* **Sun collectors** `1754`, `2254`, `2754`: the sun stands still, so set them once with -Y towards it.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1741_AlcoveFountain_SlateHood | primary | 3 x 2.08 x 3.56 | one-off | 46,028 | 8 | centre of the alcove, z = 0 at grade, basin towards -Y |
| ORRA-1742_PumpShelter_LeanTo | primary | 2.24 x 2.22 x 2.67 | one-off | 13,384 | 10 | centre between the posts, z = 0 at grade; open towards -Y, boarded on +Y and half of -X |
| ORRA-1742_PumpShelter_Lever | companion | 0.04 x 0.89 x 0.63 | one-off | 880 | 0 | the pivot pin; turns about X, 25 degrees each way |
| ORRA-1743_WellHouse_HatchGable | primary | 2.5 x 2.65 x 2.91 | one-off | 42,676 | 10 | centre of the well, z = 0 at grade, hatch towards -Y, crank on +X |
| ORRA-1744_JarRack_TiledHood | primary | 1.79 x 0.84 x 2.24 | one-off | 17,464 | 7 | on the wall face (y = 0) at grade, centre of the rack |
| ORRA-1745_CisternHouse_TapPorch | primary | 4.14 x 4.09 x 3.61 | one-off | 62,352 | 8 | centre of the front wall line (wall face at y = -0.20), z = 0 at grade, porch towards -Y |
| ORRA-1746_WaterTower_BoardedIn | primary | 3.37 x 3.41 x 6.14 | one-off | 27,088 | 4 | centre of the tower, z = 0 at grade, door and tap towards -Y |
| ORRA-1747_CasedPipe_Straight2m | primary | 2 x 0.47 x 0.63 | 2 x 0 x 0 | 14,798 | 2 | centre of the start flange; the pipe runs along +X, grade is at z = -0.21 |
| ORRA-1748_CasedPipe_Elbow90 | primary | 0.59 x 0.59 x 0.69 | 0.3 x 0.3 x 0 | 4,460 | 4 | centre of the start flange; leaves at (0.30, 0.30) towards +Y, grade is at z = -0.21 |
| ORRA-1749_CasedPipe_ValveKiosk | primary | 1 x 1.34 x 1.38 | 1 x 0 x 0 | 9,032 | 7 | centre of the start flange; the pipe runs along +X, grade is at z = -0.21, door towards -Y |
| ORRA-1750_RainButt_SlattedBooth | primary | 1.22 x 1.26 x 2.67 | one-off | 11,086 | 4 | on the wall face (y = 0) at grade, centre of the booth |
| ORRA-1751_CoveredGutter_LeafGuard2m | primary | 2 x 0.24 x 0.28 | 2 x 0 x 0 | 2,796 | 0 | centre of the rim at the start; the eaves board is behind it at y = 0.13 |
| ORRA-1751_CoveredGutter_SettlingBox | companion | 0.63 x 0.34 x 1.43 | one-off | 4,536 | 0 | centre of the rim at the start, same as the gutter |
| ORRA-1752_ShroudRotor_GableHood | primary | 1.9 x 0.7 x 2.21 | one-off | 8,694 | 2 | on the wall face (y = 0) at the height of the shaft |
| ORRA-1752_ShroudRotor_Fan | companion | 1.16 x 0.19 x 1.16 | one-off | 2,866 | 0 | centre of the hub; turns about Y |
| ORRA-1753_WindTurret_LouvredHouse | primary | 2.76 x 3.02 x 6.22 | one-off | 41,558 | 12 | centre of the tower, z = 0 at grade, door towards -Y |
| ORRA-1753_WindTurret_Drum | companion | 1.71 x 1.71 x 1.72 | one-off | 3,904 | 0 | lower bearing; turns about Z |
| ORRA-1754_SunBench_GlazedLeanTo | primary | 2.33 x 1.33 x 2.14 | one-off | 14,352 | 1 | on the wall face (y = 0) at grade, centre of the bench; the glass looks towards -Y |
| ORRA-1755_CanopyLamp_TwinEave | primary | 1.7 x 1.01 x 3.67 | one-off | 5,222 | 3 | centre of the post, z = 0 at grade; the lanterns hang along X |
| ORRA-1756_PenticeLantern_ShingleHood | primary | 1.08 x 0.7 x 1.16 | one-off | 3,934 | 3 | on the wall face (y = 0); z = 0 is the foot of the lantern |
| ORRA-1757_MeterAlcove_TiledPent | primary | 2.24 x 0.9 x 2.62 | one-off | 21,926 | 7 | on the wall line behind the alcove (y = 0) at grade, centre |
| ORRA-1758_SwingBin_CopperHood | primary | 0.68 x 0.57 x 1.26 | one-off | 3,804 | 2 | centre of the bin, z = 0 at grade, opening towards -Y |
| ORRA-1758_SwingBin_Flap | companion | 0.43 x 0.04 x 0.12 | one-off | 302 | 0 | hinge pin; turns about X, up to 70 degrees inwards |
| ORRA-1759_CulvertMouth_CoveredChannel | primary | 3.02 x 3.59 x 2.27 | one-off | 31,330 | 18 | centre of the headwall face (y = 0), z = 0 at the foot of the channel |
| ORRA-1760_FilterShed_Verandah | primary | 4.95 x 4.68 x 4.1 | one-off | 39,536 | 12 | centre of the front wall (y = 0), z = 0 at grade, verandah towards -Y |
| ORRA-2241_QuayFountain_WaveWornBlock | primary | 2.5 x 1.98 x 1.9 | one-off | 24,260 | 4 | centre, z = 0 on the quay; people stand at -Y, the sea is at +Y |
| ORRA-2242_QuayPump_StoneJacket | primary | 2.2 x 1.82 x 1.84 | one-off | 23,530 | 9 | centre, z = 0 at grade; people stand at -Y, the sea is at +Y |
| ORRA-2242_QuayPump_Lever | companion | 0.06 x 0.99 x 0.3 | one-off | 2,224 | 0 | the pivot pin; turns about X, 25 degrees each way |
| ORRA-2243_DuneWell_WindWall | primary | 2.93 x 2.78 x 2.05 | one-off | 40,888 | 7 | centre of the well, z = 0 at grade; open side towards -Y, the sea is at +Y |
| ORRA-2244_NettedJar_StoneCradle | primary | 1.35 x 1.42 x 1.6 | one-off | 19,554 | 2 | centre of the cradle, z = 0 at grade; tap towards -Y |
| ORRA-2245_HeadlandCistern_SlabDome | primary | 3.95 x 4.14 x 2.46 | one-off | 25,534 | 3 | centre, z = 0 at grade; low door towards -Y, the sea is at +Y |
| ORRA-2246_QuayTank_HoseArm | primary | 3.1 x 2.1 x 2.69 | one-off | 11,290 | 5 | centre under the vat, z = 0 on the quay; the boats lie at -Y |
| ORRA-2246_QuayTank_Arm | companion | 0.2 x 1.98 x 1.64 | one-off | 3,722 | 0 | top of the stand-pipe; turns about Z |
| ORRA-2247_StavePipe_Straight2m | primary | 2 x 0.53 x 0.45 | 2 x 0 x 0 | 12,532 | 4 | centre of the start flange; the pipe runs along +X, grade is at z = -0.21 |
| ORRA-2248_StavePipe_ThrustBend90 | primary | 0.82 x 0.82 x 0.61 | 0.3 x 0.3 x 0 | 5,960 | 2 | centre of the start flange; leaves at (0.30, 0.30) towards +Y, grade is at z = -0.21 |
| ORRA-2249_TideValve_Chest | primary | 1.03 x 0.6 x 0.69 | 1 x 0 x 0 | 7,295 | 3 | centre of the start flange; the pipe runs along +X, grade is at z = -0.21, lever towards -Y |
| ORRA-2250_LashedCask_CanvasFunnel | primary | 2.69 x 1.91 x 2.56 | one-off | 16,014 | 3 | on the wall face (y = 0) at grade, centre of the cask |
| ORRA-2251_DugoutGutter_2m | primary | 2 x 0.27 x 0.21 | 2 x 0 x 0 | 3,202 | 0 | centre of the rim at the start; the eaves board is behind it at y = 0.13 |
| ORRA-2251_DugoutGutter_EndSpout | companion | 1.03 x 0.27 x 1.33 | one-off | 6,650 | 0 | centre of the rim at the start, same as the gutter |
| ORRA-2252_ReefedRotor_WallSpar | primary | 1.24 x 0.6 x 2.1 | one-off | 5,170 | 2 | on the wall face (y = 0) at the height of the shaft |
| ORRA-2252_ReefedRotor_Sails | companion | 1.96 x 0.45 x 2.01 | one-off | 12,212 | 0 | centre of the hub; turns about Y |
| ORRA-2253_DrumTurbine_StoneBase | primary | 1.65 x 1.76 x 2.11 | one-off | 9,080 | 7 | centre of the cairn, z = 0 at grade |
| ORRA-2253_DrumTurbine_Rotor | companion | 1.24 x 1.24 x 1.45 | one-off | 4,352 | 0 | lower bearing; turns about Z |
| ORRA-2254_SaltGlassFrame_StoneWeights | primary | 2.46 x 1.69 x 1.06 | one-off | 12,454 | 5 | centre on the ground; the glass looks up and towards -Y |
| ORRA-2255_QuayLamp_FenderPost | primary | 1.41 x 1.78 x 3.46 | one-off | 8,336 | 5 | centre of the post, z = 0 on the quay; the lamp hangs towards -Y |
| ORRA-2256_LeeLantern_WindShield | primary | 0.59 x 0.59 x 1.02 | one-off | 4,644 | 1 | on the wall face (y = 0); z = 0 is the foot of the lantern |
| ORRA-2257_QuaySwitchChest_OnPiers | primary | 1.77 x 0.79 x 1.37 | one-off | 10,126 | 3 | centre of the back edge on the ground, fronts face -Y |
| ORRA-2258_NetBin_StoneFoot | primary | 0.64 x 0.75 x 1.48 | one-off | 15,712 | 3 | centre of the stone foot, z = 0 at grade; the bag hangs towards -Y |
| ORRA-2259_SeaOutfall_FlapGate | primary | 2.82 x 2.25 x 2.43 | one-off | 42,388 | 6 | centre of the wall face (y = 0), z = 0 at the foot of the pipe bed |
| ORRA-2259_SeaOutfall_Flap | companion | 0.74 x 0.16 x 0.92 | one-off | 4,310 | 0 | hinge pin; turns about X, up to 60 degrees outwards |
| ORRA-2260_TarredFilterShed_RopedRoof | primary | 3.35 x 3.34 x 3.42 | one-off | 41,026 | 17 | middle of the front wall (y = 0), z = 0 at grade, door towards -Y |
| ORRA-2741_HexFountain_TwoNewSlabs | primary | 3.57 x 3.13 x 2.2 | one-off | 7,056 | 8 | centre, z = 0 at grade |
| ORRA-2742_BoardedPump_NewCheeks | primary | 1.24 x 1.62 x 1.65 | one-off | 4,826 | 3 | axis of the pump, z = 0 at grade, spout towards -Y |
| ORRA-2742_BoardedPump_Lever | companion | 0.22 x 1.14 x 0.38 | one-off | 1,496 | 0 | the pivot pin; turns about X, 20 degrees each way |
| ORRA-2743_OldWell_SplicedPosts | primary | 2.75 x 2.5 x 3.07 | one-off | 20,942 | 13 | centre of the well, z = 0 at grade, crank on +X |
| ORRA-2744_StapledJar_IronCradle | primary | 1.11 x 1.11 x 1.72 | one-off | 11,120 | 3 | centre, z = 0 at grade |
| ORRA-2745_OldCistern_RebuiltCorner | primary | 3.33 x 2.9 x 1.97 | one-off | 32,856 | 3 | centre, z = 0 at grade, valve towards -Y |
| ORRA-2746_OldTank_NewStaves | primary | 3.89 x 3.23 x 4.59 | one-off | 17,274 | 10 | centre between the posts, z = 0 at grade; valve towards -Y, ladder on +X |
| ORRA-2747_MendedPipe_SleeveStraight2m | primary | 2 x 0.24 x 0.31 | 2 x 0 x 0 | 4,510 | 2 | centre of the start flange; the pipe runs along +X, grade is at z = -0.21 |
| ORRA-2748_MendedPipe_RivetedElbow90 | primary | 0.4 x 0.4 x 0.31 | 0.3 x 0.3 x 0 | 3,406 | 2 | centre of the start flange; leaves at (0.30, 0.30) towards +Y, grade is at z = -0.21 |
| ORRA-2749_MendedPipe_ValveBypass | primary | 1 x 0.46 x 0.57 | 1 x 0 x 0 | 6,486 | 4 | centre of the start flange; the pipe runs along +X, grade is at z = -0.21, bypass towards -Y |
| ORRA-2750_OldBarrel_NewHoops | primary | 0.91 x 1.28 x 2.34 | one-off | 10,466 | 2 | on the wall face (y = 0) at grade, centre of the barrel |
| ORRA-2751_MendedGutter_ThreeLengths2m | primary | 2 x 0.21 x 0.24 | 2 x 0 x 0 | 5,042 | 0 | centre of the rim at the start; the eaves board is behind it at y = 0.13 |
| ORRA-2752_OddBladeRotor_Yoke | primary | 0.68 x 0.4 x 1.62 | one-off | 2,868 | 2 | on the wall face (y = 0) at the height of the shaft |
| ORRA-2752_OddBladeRotor_Wheel | companion | 1.56 x 0.17 x 1.56 | one-off | 4,227 | 0 | centre of the hub; turns about Y |
| ORRA-2753_PostMill_NewWeatherboards | primary | 3.23 x 5.02 x 5.98 | one-off | 36,296 | 15 | axis of the post, z = 0 at grade, sails towards -Y, steps on +Y |
| ORRA-2753_PostMill_Sails | companion | 4.43 x 0.46 x 4.43 | one-off | 6,296 | 0 | centre of the hub at the front of the shaft; turns about Y |
| ORRA-2754_OldSunFrame_OddPanes | primary | 2.08 x 1.59 x 2.01 | one-off | 4,508 | 3 | centre on the ground; the glass looks towards -Y |
| ORRA-2755_SleevedLamp_NewShaft | primary | 0.73 x 0.57 x 4.07 | one-off | 6,008 | 4 | centre of the post, z = 0 at grade |
| ORRA-2756_OldLantern_NewPanels | primary | 0.34 x 0.51 x 0.73 | one-off | 3,526 | 2 | on the wall face (y = 0); the foot of the lantern is at z = 0.09 |
| ORRA-2757_BrickCabinet_OddDoors | primary | 1.96 x 0.72 x 2.07 | one-off | 9,058 | 2 | centre of the back edge at grade, doors towards -Y |
| ORRA-2758_OldBin_NewSlats | primary | 0.68 x 0.69 x 1.45 | one-off | 6,830 | 4 | centre of the bin, z = 0 at grade |
| ORRA-2759_OldOutfall_NewLintel | primary | 2.6 x 2.59 x 1.77 | one-off | 22,200 | 10 | centre of the headwall face (y = 0), z = 0 at the floor of the channel |
| ORRA-2760_OldFilterShed_NewPanels | primary | 4.34 x 3.22 x 3.28 | one-off | 41,090 | 7 | middle of the front wall (y = 0), z = 0 at grade, door towards -Y |

### Notes per asset

* **ORRA-1741_AlcoveFountain_SlateHood**: Roofed fountain: a stone alcove with a round arch, a slate hipped roof and an eaves course, so people stay dry while a pail fills. Two brass taps over a basin with its rim at 0.80 m, a low ledge for pails in front, a cup on a chain. The bronze plate on the back wall is blank.
* **ORRA-1742_PumpShelter_LeanTo**: Hand pump under a shingled lean-to that falls away from the user, boarded against rain on two sides. Cast-iron pump with a brass-lipped spout over a stone trough, a pail on three slats. Clear height at the front edge 2.0 m. The handle PumpShelter_Lever is separate and goes on `lever`.
* **ORRA-1742_PumpShelter_Lever**: Handle of the pump in the shelter, wrought iron with a turned wooden grip. Mount it on `lever` of PumpShelter_LeanTo.
* **ORRA-1743_WellHouse_HatchGable**: Well inside a small stone house with a steep slate roof: rain and leaves stay out of the water. Two green hatch leaves over a sill at 0.84 m, windlass with rope and pail behind them, crank on the outside. The water stands at 0.46 m and is its own slot; the shaft is modelled down to there. The leaves are fixed, one wide open and one ajar.
* **ORRA-1744_JarRack_TiledHood**: Two drinking-water jars, one glazed and one plain clay, on a rack against a house wall, kept cool and dry by a hood of clay tiles with a lead flashing. Taps at about 0.7 m, three cups on hooks, a drip bowl below.
* **ORRA-1745_CisternHouse_TapPorch**: Ashlar cistern for about 14 cubic metres. Its copper roof runs on over a porch on three posts, so three people can draw water in the rain. Trough with slatted pail stands, level gauge, green inspection door in the side (fixed). Clear height 2.1 m under the front beam; the braces beside the posts reach lower.
* **ORRA-1746_WaterTower_BoardedIn**: Water tower with its trestle boarded in and the tank behind lapped, sage-green weatherboards under a shingled hipped roof, so the water neither freezes in the wind nor collects leaves. About 6 m high, tank room 2.8 m wide on a 2.2 m base. Drop pipe with a wheel tap, float gauge on the front. The door is fixed; there is no interior.
* **ORRA-1747_CasedPipe_Straight2m**: Two metres of the 11 cm copper main, wound with straw rope and cased in a boarded box with a lead-capped lid on stone sleepers. One half of the front lid is folded open to show the lagging. Joins ORRA-0247, 0248 and 0249; the flanges stay free for spanners.
* **ORRA-1748_CasedPipe_Elbow90**: Quarter bend of the 11 cm main inside a small green chest with a copper hipped lid, on two stone sleepers. Same flange points as ORRA-0248, so it can replace it.
* **ORRA-1749_CasedPipe_ValveKiosk**: Shut-off valve of the 11 cm main in a boarded kiosk with a copper barrel roof, 1 m long between flanges. The door stands open: red hand wheel, rising spindle and a small gauge inside. Joins ORRA-0247 to 0249.
* **ORRA-1750_RainButt_SlattedBooth**: Rain butt for about 300 litres in a slatted booth against a house wall. The copper lid keeps leaves out, the downpipe goes through it with a lead collar. Tap at 0.45 m over a copper pan. The downpipe starts at 2.60 m, 7.5 cm in front of the wall.
* **ORRA-1751_CoveredGutter_LeafGuard2m**: Timber gutter with a lead lining, 2 m module, under a grid of slats that keeps leaves and birds out. Three iron straps; same pivot and eaves board distance as ORRA-0251. The slats keep their spacing across the joint. No collision, it hangs at eaves height.
* **ORRA-1751_CoveredGutter_SettlingBox**: Closed end of the covered gutter: a green settling box with a copper lid, where dirt sinks before the water goes down the pipe. Small tap at the bottom for rinsing. The downpipe ends 1.25 m below the rim.
* **ORRA-1752_ShroudRotor_GableHood**: Small wind generator for a house wall: a green iron ring shields the fan, a shingled gable keeps rain off the shaft. Copper cable pipe below. ShroudRotor_Fan goes on `fan` and turns about Y. 
* **ORRA-1752_ShroudRotor_Fan**: Fan with nine twisted copper blades and a rim, 1.16 m across. Fits the ring of ShroudRotor_GableHood with 4 cm to spare.
* **ORRA-1753_WindTurret_LouvredHouse**: Generator house: an eight-sided stone room with a louvred turret on top. The fixed louvres steer wind from any side onto an upright drum, a copper roof keeps rain out. 6.2 m to the tip, 2.8 m across. WindTurret_Drum stands on `drum` and turns about Z. The door is fixed; there is no interior.
* **ORRA-1753_WindTurret_Drum**: Upright drum with eight curved copper blades between iron spoke rings, 1.7 m across and 1.7 m high.
* **ORRA-1754_SunBench_GlazedLeanTo**: Sun collector built like a cold frame against a house: glazed sashes at 45 degrees on a low stone wall, copper risers on a black sheet behind the glass, the hot-water vessel above in a boarded box under slates. Turn it so that -Y faces the fixed sun. Glass is its own slot.
* **ORRA-1755_CanopyLamp_TwinEave**: Oak lamp post with a small slated roof of its own, two lanterns below the cross beam, their feet at 2.5 m. The blank cream plate takes a street name. `light left` and `light right` are the places for point lights; flames are a glowing slot.
* **ORRA-1756_PenticeLantern_ShingleHood**: Square lantern under a shingled pentice on two curved brackets, 1.1 m wide. The hood keeps rain off the glass and the light off upper windows. Hang it with z = 0 at 2.2 m or more. `light` is the place for a point light.
* **ORRA-1757_MeterAlcove_TiledPent**: Switch cabinet and meter box in a roofed alcove: two stone piers, brick back, pent roof of flat clay tiles with a lead flashing. Green iron cabinet with louvres, dial and brass key plate, ochre box with three copper pipes below. Doors are fixed. No writing anywhere.
* **ORRA-1758_SwingBin_CopperHood**: Litter bin of slats round a green iron bucket, with a barrel-shaped copper hood so that nothing gets soaked. SwingBin_Flap hangs on `flap` and turns about X, inwards. 1.25 m high.
* **ORRA-1758_SwingBin_Flap**: Flap of the hooded bin, sheet copper with a brass knob.
* **ORRA-1759_CulvertMouth_CoveredChannel**: Storm drain that comes out of a bank through a short stone barrel vault, 1.24 m wide and 1.17 m high inside. Iron rake 0.4 m in, two clay weep pipes in the headwall, a paved bed with its own water slot. The headwall is 2.1 m high and meant to hold ground behind it. The vault can be walked on; the rake closes the way in.
* **ORRA-1760_FilterShed_Verandah**: Water works shed in sage-green boards under one slate roof that runs on over a verandah 1.4 m deep. Outside stand a settling vat, a filter vat with tap and dial, and an open sand vat being washed. 4.5 x 2.7 m room (closed, no interior), 2.1 m clear height under the front beam; the braces beside the posts reach lower.
* **ORRA-2241_QuayFountain_WaveWornBlock**: Quay fountain: a rounded upright boulder stands between the basin and the sea, hollowed by spray at the back, with barnacles and weed at its foot. The front edge of the basin is cut by ropes that have been pulled over it for generations; a tread stone and a coil of line in front. Brass spout with a running jet in its own slot.
* **ORRA-2242_QuayPump_StoneJacket**: Hand pump whose iron barrel stands inside a jacket of rounded stone blocks, so that salt air reaches only its head and spout. A half ring of upright slabs keeps the wind and spray off whoever is pumping. Small trough below. QuayPump_Lever goes on `lever`.
* **ORRA-2242_QuayPump_Lever**: Handle of the jacketed quay pump: iron arm with a long grey wooden grip, bound with cord.
* **ORRA-2243_DuneWell_WindWall**: Low round well behind a curved screen of woven rods on driftwood stakes, up to 1.7 m high, that stops sand and spray. Plank lid with an iron flap propped open; the water is 0.65 m below the rim. A small keg stands ready. The screen is open towards -Y.
* **ORRA-2244_NettedJar_StoneCradle**: Clay water jar in a net of tarred rope, leaning in a cradle of beach stones so that the last water still reaches the tap. The net is how it was carried up from the boat, and it holds the jar if it cracks. Wooden lid tied down against the wind.
* **ORRA-2245_HeadlandCistern_SlabDome**: Headland cistern built without mortar: battered round wall and a corbelled dome of overlapping slabs, 4.0 m across and about 2.3 m high, so that no gale finds an edge. Low locked door for cleaning, tap over a hollowed stone, iron vent. Solid inside (no interior).
* **ORRA-2246_QuayTank_HoseArm**: Quay tank for filling the water casks of boats: a big coopered vat (about 1,250 l) lying on two stone saddles where the wind gets no hold, strapped down with iron. Stand-pipe with a red wheel valve; QuayTank_Arm turns on `arm` about Z.
* **ORRA-2246_QuayTank_Arm**: Swinging filling arm of the quay tank: copper pipe 1.9 m long, held by two iron rods, with a canvas hose looped back to a hook. Hose and nozzle are modelled hung up. No collision; it hangs at about 1.45 m at its lowest.
* **ORRA-2247_StavePipe_Straight2m**: Shore section of the town main: 26 cm pipe of long wooden staves with eight tightened iron bands, because salt eats copper where spray falls. Iron sockets at both ends come back to the flanges of ORRA-0247, so sections can be mixed. Lies on two beach stones, wedged with smaller ones.
* **ORRA-2248_StavePipe_ThrustBend90**: Heavy cast-iron quarter bend for the shore. A block of stone and two driven wedges behind the bend take the push of the water, which would otherwise pull the stave pipe apart. Same flange points as ORRA-0248.
* **ORRA-2249_TideValve_Chest**: Valve chest that closes by itself: an iron flap inside is held by the arm with the ball weight and falls shut when the sea pushes back up the pipe. Brass quadrant shows how far it is open. Bolted lid, barnacles on the sea side. Joins ORRA-0247 and the stave pipe.
* **ORRA-2250_LashedCask_CanvasFunnel**: Rain cask on the lee side of a house, lashed to four wall rings so that the wind cannot roll it away when it is empty. A square of sailcloth, slung from two hooks and two guyed poles, sags to a brass funnel over the bung. The sheet has no collision.
* **ORRA-2251_DugoutGutter_2m**: Gutter hollowed from one log, 2 m module, on three forged crooks. No sheet metal that salt could eat. Same pivot and eaves board distance as ORRA-0251 and 1751, but a round section of its own: join it to its own end piece. No collision, it hangs at eaves height.
* **ORRA-2251_DugoutGutter_EndSpout**: End of the dugout gutter: a stopped log with a narrower spout let in, and a chain weighted with a beach stone that leads the water down without splashing the wall. The stone hangs 1.24 m below the rim; set it over a grating or a barrel.
* **ORRA-2252_ReefedRotor_WallSpar**: Wall mounting for a sail rotor: two bolted timber posts, a braced bearing trestle, an iron drum with a tarred brake strap that is made fast to two pins. Green generator box and copper cable pipe. ReefedRotor_Sails goes on `rotor` and turns about Y; it needs 1.05 m of clear wall all round.
* **ORRA-2252_ReefedRotor_Sails**: Six sailcloth wedges on wooden spars, reefed: the outer edge is rolled up and tied, so that less cloth catches the gale. 2.0 m across, rope rim, iron stays to a bowsprit pin.
* **ORRA-2253_DrumTurbine_StoneBase**: Base of an upright rotor for open headlands: a cairn of rough stones with an iron generator pot on top, bridged by three tarred legs that hold the bearing at 2.06 m. DrumTurbine_Rotor stands on `rotor` and turns about Z.
* **ORRA-2253_DrumTurbine_Rotor**: Upright rotor made of an old cask sawn in half, the halves set off sideways between two wooden discs. Slow and heavy, runs in any wind. 1.24 m across, 1.4 m high.
* **ORRA-2254_SaltGlassFrame_StoneWeights**: Sun collector that crouches where the wind is strong: a tarred frame at only 24 degrees on low stone stacks, roped down with four beach stones. One pane was lost and is closed with a board. Turn it so that -Y faces the fixed sun. Glass is its own slot.
* **ORRA-2255_QuayLamp_FenderPost**: Quay lamp: a tarred mast with three iron stays, a rope fender at the height of a gunwale and four climbing rungs. The lantern hangs in the lee of a forged arm under a wide copper hat; one of its eight panes has been replaced by sheet copper. Foot of the lantern at 2.55 m. `light` is the place for a point light.
* **ORRA-2256_LeeLantern_WindShield**: Wall lantern that stands in a half round copper shield, open on the lee side towards -X and to the front. Mirror the actor (scale X = -1) for a wall where the wind comes from the other side. Hang it with z = 0 at 2.2 m or more. `light` is the place for a point light.
* **ORRA-2257_QuaySwitchChest_OnPiers**: Switch chest for a quay: low, riveted, on two beach stones so that a wave can run through under it. Sloping double lid with handles, a dial and three throw levers with coloured balls. Four copper cable pipes go into the ground. No writing.
* **ORRA-2258_NetBin_StoneFoot**: Litter bin that the wind can blow through: a bag of real rope netting on two iron hoops, a wooden lid on a bracket, a tarred post set in beach stones. The net is geometry, not a card, and can be cut to a card for far distances. 1.4 m high.
* **ORRA-2259_SeaOutfall_FlapGate**: Outfall through a quay or sea wall: cast pipe 0.64 m across, big rough stones, two tarred piles with a cross timber that keep drifting logs off the mouth. Barnacles and weed up to 0.6 m show the tide. SeaOutfall_Flap hangs on `flap`. The front with the flap looks towards -Y, so turn that side to the water.
* **ORRA-2259_SeaOutfall_Flap**: Cast flap of the sea outfall: the water from inland pushes it open, the tide pushes it shut. Ribbed, with a lifting ring and a short chain.
* **ORRA-2260_TarredFilterShed_RopedRoof**: Water filter house for the shore: tarred boards on nine stone piers so that a storm tide passes under it, a roof of split shakes tied down with four ropes and eight stones. Raw water in on the left (red wheel), clean water out on the right. The door is fixed; there is no interior.
* **ORRA-2741_HexFountain_TwoNewSlabs**: Six-sided slab basin, 2.4 m across, rim at 0.74 m. Two of its slabs were replaced by plain new ones, the corners are cramped with iron and a rod with a turnbuckle holds the whole ring together. The pillar has a new cap and one new spout. Water in the basin and the three jets are own slots.
* **ORRA-2742_BoardedPump_NewCheeks**: Pump made of a bored log. Its foot had rotted, so the sound part now stands on a stone block, held between two new oak cheeks that are bolted through it and also carry the lever. Lead cap, copper patch, a half-log trough with one new end. BoardedPump_Lever goes on `lever`.
* **ORRA-2742_BoardedPump_Lever**: Lever of the log pump: the long arm broke and was replaced by a new one, spliced on under two iron straps. Links and piston rod hang from the short arm.
* **ORRA-2743_OldWell_SplicedPosts**: Well that has been in use for generations: both posts stand on new feet, spliced at different heights, one stone of the curb is new and cramped to its neighbours, and part of the front roof has fresh shingles. Curb at 0.95 m. Water stands at 0.34 m inside the curb and is its own slot, so no hole in the ground is needed.
* **ORRA-2744_StapledJar_IronCradle**: Water jar that cracked and was mended with seventeen copper staples and two riveted copper bands. It hangs in a wrought cradle so that the foot carries no load; the lid is new. About 230 litres, 1.55 m high.
* **ORRA-2745_OldCistern_RebuiltCorner**: Closed rainwater cistern, 3.1 x 2.2 m and 1.9 m high. One corner fell out and was rebuilt in brick, toothed into the old stone; a buttress and iron tie plates keep the rest from following. The lid is boarded, with some new boards and a new hatch. Not enterable, the lid can be walked on.
* **ORRA-2746_OldTank_NewStaves**: Old tank tower, 4.4 m high, vat of about 5 cubic metres. New: several staves, a few lid boards, one joist, one brace, the feet of two posts, two raking props on the front, the lower half of the outlet pipe behind an iron coupling, two ladder rungs. Two extra iron hoops with tension blocks hold the vat. The raking props stand in for the cross braces on the front, so one can get in there beside the outlet pipe (0.73 m between pipe and post); clear height under the beams 2.4 m, under the new front rail 2.1 m.
* **ORRA-2747_MendedPipe_SleeveStraight2m**: Length of the copper main that has burst and been mended three ways: a lead bandage under iron clips, a cast sleeve in two halves over the old joint, and a new section let in with a wiped lead joint. Stands on two clip feet and a few bricks. Same flanges as ORRA-0247.
* **ORRA-2748_MendedPipe_RivetedElbow90**: Quarter bend made in the workshop from four straight pieces of pipe with lead seams, because no cast one was to be had. One piece is new, another has a riveted patch. Chocked up with two blocks and wedges. Same flange points as ORRA-0248.
* **ORRA-2749_MendedPipe_ValveBypass**: The old cast valve seized; its spindle was taken out and the hole closed with a plate. Water now goes round it through a new copper bypass with a small brass valve and a red wheel. 1 m module, same flanges as ORRA-0247.
* **ORRA-2750_OldBarrel_NewHoops**: Rain barrel on a small brick stand. New: three staves, two copper hoops, part of the lid, three bricks and the bend of the downpipe, which is joined to the old pipe with a clamped sleeve. Overflow pipe on the left. The downpipe comes in at 2.30 m.
* **ORRA-2751_MendedGutter_ThreeLengths2m**: Copper gutter, 2 m module, made of two old lengths with a new one let in between them under riveted lead straps, plus a riveted patch and one plain new bracket. Section, pivot and eaves board distance of ORRA-0251, so it can be mixed into a run of those. No collision, it hangs at eaves height.
* **ORRA-2752_OddBladeRotor_Yoke**: Forged yoke on a single plank that carries a small wind wheel in front of a wall, with a gear and a push rod for a pump below. The wooden pinion and the lower cross timber are replacements. OddBladeRotor_Wheel goes on `rotor` and turns about Y.
* **ORRA-2752_OddBladeRotor_Wheel**: Wind wheel, 1.56 m across, with twelve blades from different years: seven old boards, two of painted sheet iron, two new copper ones and the stump of one that has broken off. Runs with a slight wobble if you like.
* **ORRA-2753_PostMill_NewWeatherboards**: Small wind house on a post: the whole house can be turned into the wind with the long tail beam. 5.9 m to the ridge, house 1.9 x 2.4 m. New: one sill, one strut, weatherboards on two sides, a field of shingles, the shaft bearing block, two treads. PostMill_Sails goes on `sails`. The door is fixed, there is no interior, and the crossed sills block the way under it.
* **ORRA-2753_PostMill_Sails**: Four lattice sails with canvas, 4.6 m across: one arm is new, one cloth is half rolled up, one has a sewn-on patch. Tips stay 2.3 m above the ground on PostMill_NewWeatherboards. 10 to 15 turns a minute.
* **ORRA-2754_OldSunFrame_OddPanes**: Old sun collector on a trestle, once painted ochre. Of its twelve panes one is now copper, one painted sheet iron and one is made of two lapped pieces of glass; one side rail, one foot and a splint on a leg are new, so is the last turn of the pipe. Turn it so that -Y faces the fixed sun. Glass is its own slot.
* **ORRA-2755_SleevedLamp_NewShaft**: Cast-iron street lamp whose shaft broke: foot and head are the old ones, the shaft between them is a new turned timber post held by iron splints and bands. New copper hood and one new, clear pane. 3.95 m high, flame at 3.1 m. `light` is the place for a point light, the flame is a glowing slot.
* **ORRA-2756_OldLantern_NewPanels**: Square lantern on a forged scroll bracket. Three sides still have their old glass, one of them behind wire; the fourth pane was replaced by a copper sheet with punched holes. New wall board. Hang it with z = 0 at 2.2 m or more. `light` is the place for a point light.
* **ORRA-2757_BrickCabinet_OddDoors**: Street cabinet built of brick under stone slabs. One of its two iron doors is still there, the other was replaced by a plain new board door on strap hinges; new bricks in the left pier, one new cover slab, one new pipe. Doors are fixed. No writing.
* **ORRA-2758_OldBin_NewSlats**: Flared slat bin on a cast foot: three new slats stand a little higher than the old ones, one slat is still missing, the middle hoop is new copper. Half of the copper hood was replaced, too. 1.35 m high.
* **ORRA-2759_OldOutfall_NewLintel**: Square drain mouth, 0.92 x 0.92 m, with a brick floor. Its lintel cracked and was replaced by one long new stone, held to the old wall with two iron plates; two new grate bars, a few new floor bricks, one new coping stone on the right side wall. The headwall is 1.66 m high and meant to hold ground behind it. Water is its own slot; the grate closes the way in.
* **ORRA-2760_OldFilterShed_NewPanels**: Water filter house as a timber frame filled with panels: every field that failed was closed with whatever was at hand, old boards, sage-painted boards, louvres, sheet iron and new boards. One new post, corrugated iron roof with a boarded patch weighted by stones, old raw-water pipe on the left, new clean-water pipe on the right. The door is fixed; there is no interior.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_BrickFace_Replaced | 1.0 | 1024 px | 1.32 x 0.98 x 0.82, everywhere |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_Replaced | 0.5 | 512 px | 1.42 x 1.22 x 1.1, everywhere |
| M_BM_FallingWater | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_Ochre | 1.0 | 1024 px | 0.36 x 0.235 x 0.085, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaintedTimber_SignalRed | 1.0 | 1024 px | 0.36 x 0.055 x 0.04, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Tarred | 2.0 | 2048 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 65 passed clean, 9 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-2242_QuayPump_Lever: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-2243_DuneWell_WindWall: texel_density: M_BM_RopeFibre: 2.84x the density its 0.125 m tile implies
* ORRA-2244_NettedJar_StoneCradle: texel_density: M_BM_RopeFibre: 2.89x the density its 0.125 m tile implies
* ORRA-2250_LashedCask_CanvasFunnel: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-2252_ReefedRotor_WallSpar: texel_density: M_BM_RopeFibre: 2.25x the density its 0.125 m tile implies
* ORRA-2252_ReefedRotor_Sails: texel_density: M_BM_RopeFibre: 3.39x the density its 0.125 m tile implies
* ORRA-2258_NetBin_StoneFoot: texel_density: M_BM_RopeFibre: 3.64x the density its 0.125 m tile implies
* ORRA-2753_PostMill_Sails: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies
* ORRA-2756_OldLantern_NewPanels: pivot: origin is 0.088 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_WindowGlass`, `M_BM_HarborGlass` and `M_BM_HallGlass` have no textures and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* `M_BM_LampGlow` is emissive and has no texture. Drive it with a parameter so that lamps can be switched. The `light` connections say where the light belongs.
* `M_BM_FallingWater` (jets of `2241` and `2741`): opaque streaks. Pan the texture along V, or hide the section and use a water effect.
* `M_BM_WaterFilm` (water in basins, wells, troughs and drains) is a flat stand-in; swap it for the project's water.
* Slots ending in `_Replaced` are the same textures in a lighter tint; they are the new boards, stones and pipes of the repaired pieces. To age a repair, give the slot the plain material.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; plain walls, paving, ground, the sea and lamp light are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 74 files, no failure; 9 files carry a notice (texture finer or coarser than the nominal tile on a small part (8), pivot outside the body, on purpose (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 74 of 74 (`validation/orientation_report.json`).
* **Walking:** The five pieces one can enter or climb (`1741`, `1742`, `1745`, `1760`, `2746`) were walked with a stand-in: all floors named in `walk_floors.json` can be reached and no part of them is cut off. This is a geometric check with a stand-in for the character (0.36 m radius, 1.92 m tall), not a walk in Unreal.
* **Joints:** 25 joints were measured (`validation/joints.txt`). Town main pieces of the same bore, cased and mended ones included, meet `ORRA-0247` to `0249` within 7 mm at the flange. The stave pipe is thicker than the copper one and stands up to 14 mm proud at the flange. Gutters meet their own kind exactly; `2751` meets `ORRA-0251` within 11 mm. At the settling box `1751` the section changes on purpose (up to 53 mm).

## Known weak points
* Nothing here has been seen in Unreal.
* **Moving things are static.** Rotors, levers, flaps and the filling arm have usable pivots, but there is no animation. Hand wheels, doors, lids and hatches are part of their mesh and fixed.
* **No interiors** in the tank houses, wind houses and filter sheds; their doors do not open.
* **Heavy pieces:** no mesh is above 100,000 triangles; the heaviest are `1745_CisternHouse_TapPorch` with 62,264, `1741_AlcoveFountain_SlateHood` with 46,028 and `1743_WellHouse_HatchGable` with 42,622, about 1.07 million for all 74. They count on Nanite.
* **Thin things** (netting of `2258`, bars, guy ropes, lamp scrolls) may shimmer in the distance.
* **Loads and flow are rules of thumb.** Proportions were checked for plausibility, nothing was calculated.
* `OldTank_NewStaves` has a ladder without a ladder volume.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1759_CulvertMouth_CoveredChannel`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. The vault is now made of whole stones, seen from above as well, and the two open corners between vault and wall are closed. Origin, size, connection points, collision and material names are unchanged.
* `1742_PumpShelter_LeanTo`, `1743_WellHouse_HatchGable`, `1745_CisternHouse_TapPorch`, `1750_RainButt_SlattedBooth`, `1760_FilterShed_Verandah`, `2743_OldWell_SplicedPosts` and `2746_OldTank_NewStaves` (pails, casks and vats made of staves): the inside follows the taper of the outside and no longer comes out near the bottom, and the joints between the staves have proper side faces. Origin, size, connection points, collision and material names are unchanged.
* `1759_CulvertMouth_CoveredChannel`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `1744_JarRack_TiledHood`: the hood now has closed boarding and a fillet under the clay tiles, and the lowest tiles have undersides; before, one saw through the tiles from below. The lids of the two jars are closed at the rim. Origin, size, connection points, collision and material names are unchanged.
* `1759_CulvertMouth_CoveredChannel`: the back plate now goes down behind the bed and the water reaches the back and the sides; before, there was a line of light round the water. Mortar closes the slit under the coping and the joint between vault and headwall. Origin, size, connection points, collision and material names are unchanged.
