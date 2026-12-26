# Batch_008 - Roofs, galleries, doors and windows

Catalog rows **ORRA-0021 to ORRA-0060** (variant V1, `P1_Map_Core`): 40 rows, each with its own model. Moving parts, end pieces and pipe sections are separate
companion meshes. Everything is drawn for the walls and openings of Batch_005 and its building generator.

Staging only. Nothing here touches the live Orra project.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). x runs along the wall, y = 0 is the outer wall face, the wall body lies behind it.
* Roofs and gutters: z = 0 is the **wall head**. Doors: z = 0 is the **floor** (street 0.15 m lower). Windows: z = 0 is the **sill of the opening**, x = 0 its middle.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**.
* Moving parts have their pivot on the hinge or slide line. The point where they belong is in `manifest.json` under `snap.connections` of the fixed part.
* **All doors, casements and shutters open outwards**, towards the street, because hinges and straps sit on the outside. Keep the ground in front free.
* A mirrored piece means scale X = -1.

## Interfaces

| What | Value | Where it comes from |
|---|---|---|
| Grid, storey, bay | 0.5 m, 3.0 m, 4.0 m | Batch_005 |
| Wall thickness | 0.30 m stone, brick, plaster; 0.20 m timber frame; 0.16 m boards | Batch_005 |
| Roof bay | 4.0 m along x, for a building 8.0 m deep | Batch_005 footprint of 0007 |
| Pitch and eaves of the clay roof | 38 degrees, 0.38 m eaves; ridge 3.21 m above the wall head | Batch_005 |
| Hipped roof | 22 degrees with a 12 degree flare, 0.50 m eaves | chosen here |
| Curved roof | 62 degrees at the foot to 20 at the top, 3.54 m high | chosen here |
| Lean-to | 14 degrees, 3.0 m deep, meets the wall 0.75 m above its own wall head | chosen here |
| Parapet | 0.90 m high, 0.30 m thick | chosen here |
| Gutter axis | 0.448 m in front of the wall, 0.282 m below the wall head (clay roof) | gutter size from Batch_005 |
| Downpipe | radius 0.038 m, axis 0.075 m in front of the wall | radius from Batch_005 |
| Single door opening | 1.12 x 2.24 m: 0041, 0043 needs 1.20 x 2.40 with a round arch | Batch_005 / 0043 chosen here |
| Double door opening | 2.00 x 2.50 m: 0042, 0045, 0046 | Batch_005 |
| Window opening | 1.00 x 1.30 m, sill 0.90 m: 0053 to 0056, 0059 | Batch_005 |
| Shopfront opening | 2.40 x 2.15 m, sill 0.55 m: 0049 | Batch_005 |
| Round opening | diameter 0.80 m: 0051 | Batch_005 |
| Other openings | 0048: 0.80 x 0.80; 0050: 0.60 x 2.20; 0052: 1.10 x 1.70 arched; 0060: 1.12 x 0.45 m | chosen here |
| Frame play | 20 mm at each jamb, 15 to 20 mm at head and sill, closed by a mortar strip at the back | chosen here |
| Frame depth | door frames 100 mm, window frames 120 mm behind the wall face | chosen here |
| Exterior stairs | 18 risers of 0.175 m from the street (-0.15) to 3.00 m | Batch_005 storey |

## How the pieces go together

* **Roofs** repeat every 4 m along x. Close both ends: `GableEnd` (0021, 0026), `EndInfill` (0022), `SideParapet` (0025), `ShallowHipRoof_End` (0023) and `EndEave` on the
  outer low side of the last sawtooth (0024). The second end is the same mesh turned by 180 degrees, except `EndInfill` and `EndEave`, which are not turned.
* The raw side of a roof bay shows open tile ends and rafters. That is meant: it is covered by the next bay or by the end piece.
* **Roof on the row house ORRA-0007:** put `ClayGableRoof_AtticWall4x8` on the wall heads at z = 3.0 and the clay roof with its gable ends at z = 3.75. With the clay roof straight on
  the walls the house looks right too, but the slope is too low above the stair and a player **cannot get into the attic**. The curved roof 0026 has enough headroom without the ring.
* The round opening in the gable ends takes 0051; the trimmed opening in `FlatParapetRoof_LanternBay4m` takes 0032.
* **Rainwater:** 0028 and 0029 snap to the `gutter` points of the roofs, `Downspout_SwanNeck` hangs under `RainGutter_Outlet`, then `Pipe3m` and `DrainShoe`.
* **Stairs 0039 and 0040:** use a door that opens to the right, for example ORRA-0041 mirrored. As built it opens to the left and the open leaf stands in the way of the stair.
* **Right end of the gallery 0037:** `TimberGallery_End` mirrored. The left end as built.
* **Shutters:** 0054 is modelled open, 0055 closed. Both turn on two `Shutter_Pintle` hooks per leaf. 0053 can only open its casements when the shutters lie open.

## Moving parts

| Part | Axis | Range |
|---|---|---|
| PlankDoor_Leaf (0041) | vertical, left | 0 to 110 degrees outwards, 95 inside 0046, 100 on the stone stair 0040 |
| WarehouseDoor leaves (0042) | vertical, both sides | 0 to 105 |
| TownDoor_Leaf (0043) | vertical, left | 0 to 105 |
| CellarHatch leaves (0044) | centre of the strap knuckles, along the slope | 0 to 115 |
| SlidingDoor_Leaf (0045) | slides along +x | 0 to 2.26 m, needs 3.5 m of free wall to the right |
| Kitchen shutters (0048) | vertical | 0 to 175 |
| ClerestoryWindow_Vent (0050) | horizontal, lower edge | 0 to 35 inwards |
| RoundWindow_Sash (0051) | horizontal, middle | 0 to 60, lower edge outwards |
| CasementWindow leaves (0053) | vertical | 0 to 95 outwards |
| LouveredShutter (0054) | vertical | open as built, 180 to close |
| PlankShutter (0055) | vertical | 0 to 170 outwards, take the bar off first |
| LouverBlind_Blade (0056) | horizontal, 17 pieces | -38 open to +45 shut |
| TransomWindow_Sash (0060) | horizontal, middle | 0 to 40 |
| RoofLantern_VentSash (0032), SawtoothRoof_VentSash (0024) | horizontal, top edge | outwards |
| RoofCowl_Hood (0034) | vertical, middle | free, it turns with the wind |

## Glass

Follow `UNREAL_IMPORT.md`, section 4c. For closed buildings use the opaque dark glass and keep Nanite on. Only two pieces should be see-through, with Nanite off and two automatic
LODs: the display window 0049 and the glass roof panel 0058. The roof lantern 0032 needs it only if the player can stand in the room below.
No slot in this batch has to be two-sided.
