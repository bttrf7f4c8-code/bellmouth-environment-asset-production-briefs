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

