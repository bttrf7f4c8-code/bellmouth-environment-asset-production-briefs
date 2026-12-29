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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0021_ClayGableRoof_Bay4m | primary | 4.06 x 9.02 x 3.73 | 4 x 0 x 0 | 47,002 | 2 | front left corner of the bay: x = 0 on the bay line, y = 0 on the front wall face, z = 0 on the wall head |
| ORRA-0021_ClayGableRoof_GableEnd | companion | 0.59 x 9.02 x 3.77 | one-off | 9,266 | 4 | same corner as the bay it closes: x = 0 on the bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-0021_ClayGableRoof_AtticWall4x8 | companion | 4.01 x 8.09 x 0.76 | one-off | 2,232 | 4 | front left corner of the plan: x = 0, y = 0 front wall face, z = 0 on the wall head of the house |
| ORRA-0022_SeamMetalRoof_LeanTo4m | primary | 4 x 3.37 x 1.17 | 4 x 0 x 0 | 8,674 | 1 | front left corner: x = 0 bay line, y = 0 outer face of the low front wall, z = 0 wall head |
| ORRA-0022_SeamMetalRoof_EndInfill | companion | 0.07 x 2.8 x 0.7 | one-off | 2,128 | 1 | same corner as the bay it closes: x = 0 on the bay line, y = 0 outer face of the low wall, z = 0 wall head |
| ORRA-0023_ShallowHipRoof_End | primary | 4.69 x 9.22 x 2.05 | one-off | 16,005 | 6 | front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head |
| ORRA-0023_ShallowHipRoof_Mid4m | companion | 4.02 x 9.15 x 2.04 | 4 x 0 x 0 | 12,120 | 4 | front left corner of the bay, z = 0 wall head |
| ORRA-0024_SawtoothRoof_Bay4m | primary | 4.09 x 8.22 x 2.64 | 4 x 0 x 0 | 13,920 | 5 | front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head |
| ORRA-0024_SawtoothRoof_VentSash | companion | 0.29 x 0.71 x 0.8 | one-off | 384 | 1 | hinge line, middle of the top edge |
| ORRA-0024_SawtoothRoof_EndEave | companion | 0.15 x 8.2 x 0.22 | one-off | 1,214 | 1 | same corner as the last bay, x = 0 in its valley gutter |
| ORRA-0025_FlatParapetRoof_Bay4m | primary | 4 x 8.36 x 1.24 | 4 x 0 x 0 | 19,410 | 4 | front left corner: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-0025_FlatParapetRoof_SideParapet | companion | 0.42 x 8 x 1 | one-off | 1,644 | 1 | same corner as the bay it closes |
| ORRA-0025_FlatParapetRoof_LanternBay4m | companion | 4 x 8.36 x 1.25 | 4 x 0 x 0 | 19,474 | 5 | front left corner: x = 0 bay line, y = 0 front wall face, z = 0 wall head |
| ORRA-0026_CurvedSlateRoof_Bay4m | primary | 4.01 x 8.97 x 3.98 | 4 x 0 x 0 | 26,188 | 10 | front left corner of the bay: y = 0 front wall face, z = 0 wall head |
| ORRA-0026_CurvedSlateRoof_GableEnd | companion | 0.5 x 8.96 x 3.99 | one-off | 4,940 | 2 | same corner as the bay it closes |
| ORRA-0027_RidgeCap_CrestedStrip2m | primary | 2.04 x 0.52 x 0.46 | 2 x 0 x 0 | 3,260 | 1 | start of the strip on the ridge line of the roof (point `ridge` of ORRA-0021) |
| ORRA-0027_RidgeCap_EndFinial | companion | 0.41 x 0.51 x 0.65 | one-off | 3,588 | 2 | outer end on the ridge line; the tile runs along +X |
| ORRA-0028_RainGutter_Straight2m | primary | 2 x 0.16 x 0.12 | 2 x 0 x 0 | 1,038 | 1 | start of the piece, centre of the half circle at rim height (point `gutter_front` of the roofs) |
| ORRA-0028_RainGutter_Outlet | companion | 0.5 x 0.16 x 0.22 | 0.5 x 0 x 0 | 799 | 2 | start of the piece, centre of the half circle at rim height |
| ORRA-0028_RainGutter_StopEnd | companion | 0.11 x 0.15 x 0.09 | one-off | 276 | 1 | joint with the gutter, centre of the half circle at rim height |
| ORRA-0029_RainGutter_OutsideCorner | primary | 0.58 x 0.58 x 0.12 | one-off | 690 | 2 | crossing of the two gutter axes at rim height |
| ORRA-0029_RainGutter_InsideCorner | companion | 0.57 x 0.57 x 0.19 | one-off | 714 | 2 | crossing of the two gutter axes at rim height |
| ORRA-0030_Downspout_DrainShoe | primary | 0.48 x 0.71 x 1.71 | one-off | 2,220 | 2 | wall face on the pipe axis at floor level; the street is 0.15 m lower |
| ORRA-0030_Downspout_SwanNeck | companion | 0.15 x 0.5 x 1.07 | one-off | 928 | 3 | wall face at the pipe joint |
| ORRA-0030_Downspout_Pipe3m | companion | 0.15 x 0.12 x 3 | 0 x 0 x 3 | 1,088 | 1 | wall face at the lower joint |
| ORRA-0031_TimberTruss_QueenPost8m | primary | 0.35 x 7.9 x 3.03 | one-off | 5,448 | 6 | bay line (middle of the truss) at the front wall face, z = 0 wall head |
| ORRA-0032_RoofLantern | primary | 1.83 x 2.45 x 1.61 | one-off | 9,360 | 2 | centre of the kerb on the roof surface |
| ORRA-0032_RoofLantern_VentSash | companion | 0.21 x 0.59 x 0.49 | one-off | 444 | 1 | hinge line, middle of the top edge |
| ORRA-0033_ChimneyStack_Ridge | primary | 1.18 x 0.95 x 2.59 | one-off | 13,838 | 3 | centre of the stack on the ridge line (point `ridge` of ORRA-0021) |
| ORRA-0034_RoofCowl_Base | primary | 0.78 x 0.86 x 1.58 | one-off | 3,996 | 2 | centre on the ridge line of a 38 degree roof (point `ridge` of ORRA-0021) |
| ORRA-0034_RoofCowl_Hood | companion | 0.86 x 0.39 x 0.66 | one-off | 1,158 | 2 | turning axis at the top of the copper neck |
| ORRA-0035_TimberBalcony_3m | primary | 3 x 1.48 x 2.37 | one-off | 14,043 | 8 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-0036_StoneCorbelBalcony | primary | 2.53 x 1.03 x 1.86 | one-off | 5,072 | 8 | middle of the balcony on the wall face, z = 0 finished floor |
| ORRA-0037_TimberGallery_Bay4m | primary | 4.01 x 2.36 x 3.71 | 4 x 0 x 0 | 21,725 | 5 | wall face at the bay line, z = 0 finished floor (street 0.15 m lower) |
| ORRA-0037_TimberGallery_End | companion | 0.82 x 2.37 x 3.71 | one-off | 3,778 | 4 | same corner as the bay it closes |
| ORRA-0038_GalleryScreen_Louvered | primary | 1.89 x 0.06 x 1.82 | 2 x 0 x 0 | 4,328 | 1 | middle of the gap between two posts, floor level, plane of the posts |
| ORRA-0039_TimberStair_QuarterTurn | primary | 4.99 x 3.59 x 4.37 | one-off | 22,301 | 17 | wall face on the axis of the upper door, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-0040_StoneStair_WallFlight | primary | 6.35 x 1.29 x 4.15 | one-off | 9,786 | 11 | wall face in the middle of the upper platform, z = 0 ground-floor level; street at -0.15 m, platform at 3.0 m |
| ORRA-0041_PlankDoor_Frame | primary | 1.12 x 0.18 x 2.24 | one-off | 1,680 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0041_PlankDoor_Leaf | companion | 0.94 x 0.11 x 2.12 | one-off | 3,110 | 1 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-0042_WarehouseDoor_Frame | primary | 2 x 0.35 x 2.61 | one-off | 2,932 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0042_WarehouseDoor_LeafLeft | companion | 0.94 x 0.11 x 2.36 | one-off | 3,798 | 1 | hinge axis at floor level |
| ORRA-0042_WarehouseDoor_LeafRight | companion | 0.9 x 0.11 x 2.36 | one-off | 3,552 | 1 | hinge axis at floor level |
| ORRA-0043_TownDoor_ArchedFrame | primary | 1.2 x 0.19 x 2.4 | one-off | 2,474 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-0043_TownDoor_Leaf | companion | 1.01 x 0.12 x 1.77 | one-off | 3,532 | 1 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-0044_CellarHatch_Kerb | primary | 1.45 x 1.5 x 1.47 | one-off | 1,940 | 3 | wall face in the middle of the hatch, z = 0 floor level; street at -0.15 m |
| ORRA-0044_CellarHatch_LeafLeft | companion | 0.6 x 1.31 x 0.38 | one-off | 2,940 | 1 | centre line of the strap knuckles at the upper end; the leaf is modelled lying closed on the sloped kerb |
| ORRA-0044_CellarHatch_LeafRight | companion | 0.56 x 1.3 x 0.38 | one-off | 3,111 | 1 | centre line of the strap knuckles at the upper end; the leaf is modelled lying closed on the sloped kerb |
| ORRA-0045_SlidingDoor_Track | primary | 4.8 x 0.26 x 2.94 | one-off | 3,946 | 1 | middle of the opening on the outer wall face, floor level |
| ORRA-0045_SlidingDoor_Leaf | companion | 2.24 x 0.12 x 2.72 | one-off | 7,334 | 1 | wheel axle height, middle of the leaf, on the rail plane; slides along X |
| ORRA-0046_StoneDoorFrame_Recessed | primary | 2 x 0.37 x 2.61 | one-off | 9,208 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0047_CarvedDoorFrame | primary | 1.63 x 0.14 x 2.58 | one-off | 7,084 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-0048_KitchenWindow | primary | 0.88 x 0.26 x 0.8 | one-off | 1,568 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0048_KitchenWindow_ShutterLeft | companion | 0.41 x 0.05 x 0.78 | one-off | 644 | 1 | hinge line at the lower edge, modelled closed |
| ORRA-0048_KitchenWindow_ShutterRight | companion | 0.41 x 0.05 x 0.78 | one-off | 644 | 1 | hinge line at the lower edge, modelled closed |
| ORRA-0049_DisplayWindow_Canted | primary | 2.57 x 0.67 x 2.83 | one-off | 7,866 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0050_ClerestoryWindow | primary | 0.6 x 0.16 x 2.2 | one-off | 1,664 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0050_ClerestoryWindow_Vent | companion | 0.45 x 0.08 x 0.45 | one-off | 728 | 1 | hinge line, middle of the lower edge on the room side |
| ORRA-0051_RoundWindow_Frame | primary | 0.81 x 0.09 x 0.81 | one-off | 1,200 | 12 | centre of the round opening on the outer wall face |
| ORRA-0051_RoundWindow_Sash | companion | 0.68 x 0.1 x 0.65 | one-off | 1,256 | 1 | horizontal axle through the centre |
| ORRA-0052_ArchedLeadedWindow | primary | 1.1 x 0.18 x 1.7 | one-off | 3,874 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0053_CasementWindow_Frame | primary | 1 x 0.16 x 1.3 | one-off | 1,056 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0053_CasementWindow_LeafLeft | companion | 0.44 x 0.09 x 1.16 | one-off | 880 | 1 | hinge line at the lower edge, modelled closed |
| ORRA-0053_CasementWindow_LeafRight | companion | 0.43 x 0.06 x 1.16 | one-off | 644 | 1 | hinge line at the lower edge, modelled closed |
| ORRA-0054_LouveredShutter_OpenLeft | primary | 0.51 x 0.05 x 1.28 | one-off | 2,060 | 1 | hinge line at the lower edge, modelled open against the wall |
| ORRA-0054_LouveredShutter_OpenRight | companion | 0.51 x 0.05 x 1.28 | one-off | 2,060 | 1 | hinge line at the lower edge, modelled open against the wall |
| ORRA-0054_LouveredShutter_Holdback | companion | 0.05 x 0.16 x 0.18 | one-off | 400 | 1 | wall face on the axis of the hook |
| ORRA-0054_Shutter_Pintle | companion | 0.03 x 0.11 x 0.08 | one-off | 206 | 1 | hinge line, at the height of the strap hinge |
| ORRA-0055_PlankShutter_ClosedLeft | primary | 0.54 x 0.07 x 1.27 | one-off | 1,276 | 1 | hinge line at the lower edge, modelled closed |
| ORRA-0055_PlankShutter_ClosedRight | companion | 0.51 x 0.07 x 1.27 | one-off | 1,136 | 1 | hinge line at the lower edge, modelled closed |
| ORRA-0055_PlankShutter_Bar | companion | 0.87 x 0.02 x 0.06 | one-off | 200 | 1 | middle of the bar, front face of the closed shutters |
| ORRA-0056_LouverBlind_Frame | primary | 0.96 x 0.05 x 1.27 | one-off | 1,868 | 4 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0056_LouverBlind_Blade | companion | 0.87 x 0.07 x 0.05 | one-off | 212 | 1 | axle in the middle of the blade, modelled at the usual slope |
| ORRA-0056_LouverBlind_TiltRod | companion | 0.02 x 0.03 x 1.15 | one-off | 1,496 | 1 | lowest staple |
| ORRA-0057_WindowPlanterLedge | primary | 1.1 x 0.37 x 0.57 | one-off | 7,306 | 1 | wall face in the middle, z = 0 on top of the ledge board |
| ORRA-0058_GlassRoofPanel_1x2m | primary | 1 x 2.03 x 0.08 | 1 x 2 x 0 | 1,836 | 1 | lower left corner; the panel lies in the XY plane, water runs towards -Y |
| ORRA-0059_WindowGrille_Bellied | primary | 1.2 x 0.28 x 1.64 | one-off | 5,006 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0060_TransomWindow_Frame | primary | 1.12 x 0.12 x 0.45 | one-off | 1,184 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-0060_TransomWindow_Sash | companion | 0.4 x 0.06 x 0.32 | one-off | 640 | 1 | horizontal axle through the middle |

### Notes per asset

* **ORRA-0021_ClayGableRoof_Bay4m**: Bay for a building 8 m deep between the outer wall faces, 38 degrees. Repeats every 4 m along +X. Purlins end on the bay lines, where a truss (ORRA-0031) or a gable wall carries them. Rafters and boarding are modelled underneath, so the attic can stay open. No gutter included: ORRA-0028 snaps to the gutter points.
* **ORRA-0021_ClayGableRoof_GableEnd**: Verge with barge boards, pendant and a plastered gable wall 0.30 m thick. The round opening is 0.80 m and takes ORRA-0051. For the other end of the row turn it by 180 degrees and put it at (4 n, 8, 0). The opening is empty without the window.
* **ORRA-0021_ClayGableRoof_AtticWall4x8**: Wall ring 4 x 8 m, 0.75 m high, for the row house ORRA-0007 (Batch_005). Set it on the wall heads at z = 3.0 and the roof bay with its gable ends 0.75 m higher. Without it the slope leaves too little headroom at the stair head and the attic cannot be entered. Not needed under the curved roof ORRA-0026.
* **ORRA-0022_SeamMetalRoof_LeanTo4m**: Lean-to roof, 14 degrees, 3 m deep, against a wall at y = 3. Repeats every 4 m along +X; the end pieces ORRA-0022 EndInfill close the triangle over a level side wall. The lead apron covers the joint with the wall.
* **ORRA-0022_SeamMetalRoof_EndInfill**: Boarded triangle for the open end of the lean-to over a level side wall. Put it 0.05 m inside the bay line; the same mesh, not turned, closes the other end. Leave it out where the side wall already follows the roof.
* **ORRA-0023_ShallowHipRoof_End**: Half of a hipped roof for a building 8 m deep: 22 degrees with a 12 degree flare at the eaves, 0.50 m overhang. Two ends, the second turned by 180 degrees at (8, 8, 0), cover an 8 x 8 m house. Put middle bays between them for longer houses. Boarded ceiling at wall-head level.
* **ORRA-0023_ShallowHipRoof_Mid4m**: Middle bay between two hip ends. Repeats every 4 m along +X.
* **ORRA-0024_SawtoothRoof_Bay4m**: One tooth, 4 m along +X and 8 m across. Repeats every 4 m along +X: the low edge of each tooth laps over the valley gutter of the next, so the two edges are not meant to match. Steep glazing faces -X, away from the fixed sun; the boarded slope drains into the valley gutter of the next tooth. Two lights are open for the vent sashes. The last tooth of a row needs ORRA-0024 EndEave. Underside is open and boarded; a trussed beam carries the valley.
* **ORRA-0024_SawtoothRoof_VentSash**: Turns about the Y axis; opening outwards by up to 35 degrees lifts the lower edge towards -X.
* **ORRA-0024_SawtoothRoof_EndEave**: Wall plate and fascia for the outer low side of the last sawtooth bay. Without it a slot 7 cm high stays open over the wall. Gutters ORRA-0028 fit on the `gutter` point, turned by 90 degrees.
* **ORRA-0025_FlatParapetRoof_Bay4m**: Walkable roof for a 4 x 8 m terrace house: clay paviours falling to a front scupper, lead upstands, parapets 0.90 m high front and back, beams and boarded ceiling below. Repeats every 4 m; ORRA-0025 SideParapet closes the ends.
* **ORRA-0025_FlatParapetRoof_SideParapet**: Side parapet 0.30 m thick on the inside of the bay line. For the other end turn it by 180 degrees and put it at (4 n, 8, 0).
* **ORRA-0025_FlatParapetRoof_LanternBay4m**: Walkable roof for a 4 x 8 m terrace house: clay paviours falling to a front scupper, lead upstands, parapets 0.90 m high front and back, beams and boarded ceiling below. Repeats every 4 m; ORRA-0025 SideParapet closes the ends. With a trimmed opening of 1.23 x 1.85 m for the lantern ORRA-0032.
* **ORRA-0026_CurvedSlateRoof_Bay4m**: Bow-shaped roof on plank ribs, 8 m deep, 3.5 m high, flared at the eaves. The slope runs from 62 degrees at the wall to 20 degrees at the ridge, so ORRA-0027, 0032 to 0034 do not sit on it. Open underneath: ribs, boards and collars are modelled. Repeats every 4 m.
* **ORRA-0026_CurvedSlateRoof_GableEnd**: Bow-shaped brick gable, 0.30 m thick, with verge boards and a fixed clay louvre. For the other end turn it by 180 degrees and put it at (4 n, 8, 0).
* **ORRA-0027_RidgeCap_CrestedStrip2m**: Five bell-shaped terracotta ridge tiles with pierced crests on a mortar bed. Covers the plain half-round tiles of a 38 degree clay or slate ridge. Repeats every 2 m along +X.
* **ORRA-0027_RidgeCap_EndFinial**: Closed end tile with a turned knob for the verge. Put it at the outer end of the ridge; for the other end turn it by 180 degrees.
* **ORRA-0028_RainGutter_Straight2m**: Half-round copper gutter, 130 mm wide, for a fascia 68 mm behind the axis. Repeats every 2 m along +X; the outside is -Y.
* **ORRA-0028_RainGutter_Outlet**: Half-metre gutter piece with a funnel outlet and leaf strainer. ORRA-0030 SwanNeck hangs on the outlet point.
* **ORRA-0028_RainGutter_StopEnd**: Closed end, the plate stands 16 mm above the rim. Right-hand end seen from the street.
* **ORRA-0029_RainGutter_OutsideCorner**: Outside corner: the gutter comes along +X with the street at -Y and turns to +Y. Legs 0.5 m from the axis crossing.
* **ORRA-0029_RainGutter_InsideCorner**: Inside corner with splash guard: comes along +X and turns to -Y. Legs 0.5 m from the axis crossing.
* **ORRA-0030_Downspout_DrainShoe**: Lower part: cast-iron pipe and shoe, copper pipe above 0.92 m, stone gully with a grate on the street. SwanNeck fits on the joint for a one-storey wall; one Pipe3m per extra storey.
* **ORRA-0030_Downspout_SwanNeck**: Head with a small rain hopper. Reaches the outlet of ORRA-0028 on a 38 degree eave with 0.38 m overhang, wall head 1.5 m above the joint.
* **ORRA-0030_Downspout_Pipe3m**: Three-metre extension for each extra storey.
* **ORRA-0031_TimberTruss_QueenPost8m**: Queen-post truss for the 8 m clay roof ORRA-0021, one per bay line. Carries the purlins and the ridge board of that roof. The free height between the queen posts is 0.26 m tie beam to 1.0 m straining beam, so it is a storage loft, not a walkway.
* **ORRA-0032_RoofLantern**: Glazed lantern on a timber kerb with lead aprons for a flat roof. The underside is open: use it over the opening of ORRA-0025 LanternBay. Two lights are open for the vent sashes. Glass: use the opaque dark material with Nanite on; take the see-through one (Nanite off, 2 automatic LODs) only if the room below is open to the player.
* **ORRA-0032_RoofLantern_VentSash**: Top-hung vent. Turns about the Y axis; up to 40 degrees outwards (lower edge towards +X). For the west side turn the mesh by 180 degrees.
* **ORRA-0033_ChimneyStack_Ridge**: Stack 0.94 x 0.62 m of coursed blocks that straddles a 38 degree ridge, long side along the ridge. Lead flashing is shaped for that slope. The part below the ridge line is meant to disappear in the roof; lower it for steeper roofs. No smoke and no flue inside.
* **ORRA-0034_RoofCowl_Base**: Louvred timber base with a copper saddle. The hood is a separate mesh on the `hood_axis` point and turns with the wind.
* **ORRA-0034_RoofCowl_Hood**: Turns freely about Z. The opening is on -X, the vane plate on +X, so the opening looks away from the wind when the plate trails.
* **ORRA-0035_TimberBalcony_3m**: 3.0 x 1.2 m, on five joists that run 0.27 m into a 0.30 m wall and three curved brackets. Railing 1.02 m. Give the door above it the same floor level.
* **ORRA-0036_StoneCorbelBalcony**: 2.5 x 1.0 m: three slabs with a moulded edge on four rounded corbels, bellied iron railing 1.02 m with a scroll panel. Corbels end at the wall face; place it on a stone, brick or plaster wall.
* **ORRA-0037_TimberGallery_Bay4m**: Ground-floor gallery 2 m deep, posts every 2 m (half a spacing from the bay lines), shingle roof, slatted valance against the low sun. Repeats every 4 m along +X. Free height 2.28 m under the valance, 1.9 m clear between the brace feet and 2.3 m in the middle of the bay. The roof meets the wall at 3.37 m: keep windows of the next storey above 3.55 m.
* **ORRA-0037_TimberGallery_End**: Left end with post, side rail and boarded gable. The right-hand end is not a turned copy (the wall side would be wrong): use a mirrored instance (scale X = -1) at the last bay line.
* **ORRA-0038_GalleryScreen_Louvered**: Fits between two posts of ORRA-0037 (2 m apart, 0.16 m thick). Fixed louvres above, sawn boards below, iron hooks at the posts. One louvre has slipped out of its housing.
* **ORRA-0039_TimberStair_QuarterTurn**: Quarter turn: nine risers away from the wall, landing 1.06 m square, nine risers along the wall. Riser 0.175, going 0.265, clear width 0.93 m. Needs a wall length of 4.0 m to the left and 1.1 m to the right of the door axis and 3.3 m of street depth. The platform is wider on the right: use a door whose leaf opens to that side (ORRA-0041 with X scale -1), or the open leaf stands in the way of the stair.
* **ORRA-0040_StoneStair_WallFlight**: One straight flight along the wall: 18 risers of 0.175, going 0.285, width 1.25 m, platform 1.44 x 1.25 m. A storage niche 0.95 m deep under the platform and a small one beside it are real openings with their own collision. Needs 5.6 m of wall to the left of the door axis. Use a door whose leaf opens to the right (ORRA-0041 with X scale -1), or the open leaf stands in the way of the stair. The back is a plain closed face, 10 mm behind the wall line.
* **ORRA-0041_PlankDoor_Frame**: Frame for an opening of 1.12 x 2.24 m. The leaf hangs on the `hinge` point.
* **ORRA-0041_PlankDoor_Leaf**: Ledged and braced plank leaf on outside straps. Opens outwards, towards the street, by up to 110 degrees about Z.
* **ORRA-0042_WarehouseDoor_Frame**: Frame for an opening of 2.0 x 2.5 m with a stone sill flush with the floor.
* **ORRA-0042_WarehouseDoor_LeafLeft**: Left leaf seen from the street, runs along +X, carries the cover strip, lock and ring; opens first. Opens outwards by up to 105 degrees.
* **ORRA-0042_WarehouseDoor_LeafRight**: Right leaf, runs along -X. Opens outwards by up to 105 degrees.
* **ORRA-0043_TownDoor_ArchedFrame**: Frame for a round-arched opening 1.20 x 2.40 m (springing at 1.80 m) with a transom at 1.86 m and a glazed fan above it.
* **ORRA-0043_TownDoor_Leaf**: Six-panel leaf in worn blue paint. Opens outwards by up to 105 degrees.
* **ORRA-0044_CellarHatch_Kerb**: Sloping cellar entrance against a wall, 1.44 x 1.50 m. Three steps and a dark pit reach 0.7 m below the street: cut a hole of 1.04 x 1.30 m into the ground or keep the leaves shut.
* **ORRA-0044_CellarHatch_LeafLeft**: Left leaf, covers the joint. The hinge line slopes with the kerb (14.9 degrees): turn about the arrow of the `hinge` point, 0 to 115 degrees.
* **ORRA-0044_CellarHatch_LeafRight**: Right leaf. The hinge line slopes with the kerb (14.9 degrees): turn about the arrow of the `hinge` point, 0 to 115 degrees.
* **ORRA-0045_SlidingDoor_Track**: Track, weather hood, floor guides and stop post, mounted outside the wall. Covers openings up to 2.0 x 2.5 m; needs 3.5 m of free wall to the right of the door axis.
* **ORRA-0045_SlidingDoor_Leaf**: Closed at 0; open at X = +2.26 m. Modelled in the closed position in front of the wall. The floor guide holds the lower edge.
* **ORRA-0046_StoneDoorFrame_Recessed**: Splayed stone frame that turns a 2.0 x 2.5 m opening into a 1.12 x 2.24 m door 0.165 m behind the face. ORRA-0041 fits into it on the `door` point (0.065 m deeper than usual).
* **ORRA-0047_CarvedDoorFrame**: Carved surround laid on the wall around a 1.12 x 2.24 m opening: twisted cord pilasters, rosettes, scallop frieze and a lead-covered cornice. Needs 0.25 m of plain wall beside and 0.35 m above the opening and no other surround. ORRA-0041 fits behind it.
* **ORRA-0048_KitchenWindow**: For an opening of 0.80 x 0.80 m. Four lights, iron catch, pins for the two small shutters.
* **ORRA-0048_KitchenWindow_ShutterLeft**: Left leaf seen from the street. Swings outwards by 0 to 175 degrees.
* **ORRA-0048_KitchenWindow_ShutterRight**: Right leaf seen from the street. Swings outwards by 0 to 175 degrees.
* **ORRA-0049_DisplayWindow_Canted**: Canted display window for the shopfront opening of the building generator (2.40 x 2.15 m, sill 0.55 m). Projects 0.46 m over the street, blank cream fascia without lettering, two display steps inside, open to the room at the back. Needs 0.45 m of plain wall below the sill. Glass: use the see-through material, Nanite off and 2 automatic LODs, because the goods must be visible.
* **ORRA-0050_ClerestoryWindow**: For a tall opening of 0.60 x 2.20 m, meant for high walls, halls and workshops. Eight fixed lights and a hopper vent on top.
* **ORRA-0050_ClerestoryWindow_Vent**: Hopper vent: turns about the X axis, upper edge up to 35 degrees into the room.
* **ORRA-0051_RoundWindow_Frame**: Ring frame for a round opening of 0.80 m, as in ORRA-0021 GableEnd.
* **ORRA-0051_RoundWindow_Sash**: Pivots about the X axis: lower edge outwards by up to 60 degrees.
* **ORRA-0052_ArchedLeadedWindow**: Fixed two-light window for a round-arched opening of 1.10 x 1.70 m. Every quarry is its own piece of glass and leans a little, so reflections break up.
* **ORRA-0053_CasementWindow_Frame**: Frame for the standard window opening of 1.00 x 1.30 m.
* **ORRA-0053_CasementWindow_LeafLeft**: Left leaf with cover strip and bolt, opens first. Opens outwards by up to 95 degrees; shutters of ORRA-0054 must lie open on the wall, and it stays shut behind ORRA-0055, 0056 or 0059.
* **ORRA-0053_CasementWindow_LeafRight**: Right leaf. Opens outwards by up to 95 degrees; shutters of ORRA-0054 must lie open on the wall, and it stays shut behind ORRA-0055, 0056 or 0059.
* **ORRA-0054_LouveredShutter_OpenLeft**: Left leaf for an opening of 1.00 x 1.30 m, 0 degrees = open flat on the wall. 180 degrees about Z closes it; 0.50 m of free wall is needed beside the opening.
* **ORRA-0054_LouveredShutter_OpenRight**: Right leaf for an opening of 1.00 x 1.30 m, 0 degrees = open flat on the wall. 180 degrees about Z closes it; 0.50 m of free wall is needed beside the opening.
* **ORRA-0054_LouveredShutter_Holdback**: Turning hook that keeps an open shutter on the wall. Put it 12 mm beside the outer edge of the open leaf, 0.6 m above the sill; turn it about Y to release.
* **ORRA-0054_Shutter_Pintle**: Hook for one strap of the shutters ORRA-0054 and ORRA-0055: two per leaf. The hinge line lies 52 mm in front of the wall, so the leaf clears a stone surround of up to 30 mm.
* **ORRA-0055_PlankShutter_ClosedLeft**: Left leaf with cover strip. For an opening of 1.00 x 1.30 m; swings outwards up to 170 degrees once the bar is off.
* **ORRA-0055_PlankShutter_ClosedRight**: Right leaf. For an opening of 1.00 x 1.30 m; swings outwards up to 170 degrees once the bar is off.
* **ORRA-0055_PlankShutter_Bar**: Loose iron bar that lies in the four staples. Lift or hide it before the leaves move.
* **ORRA-0056_LouverBlind_Frame**: Frame that stands flush with the wall face in the 1.00 x 1.30 m opening and clears the window sill of ORRA-0053 behind it. 17 blades turn on the `blade` points.
* **ORRA-0056_LouverBlind_Blade**: One blade, 38 degrees from horizontal. Use one mesh for all 17 positions. Turn about X: -38 degrees = level and open, +45 degrees = shut.
* **ORRA-0056_LouverBlind_TiltRod**: Tilt rod in front of the blades. When the blades turn by an angle it follows their front edge (radius 40 mm).
* **ORRA-0057_WindowPlanterLedge**: Ledge with box, soil and herbs for a 1.00 m window. Put it 0.30 m below the sill. Shutters that open outwards pass over it. Leaves are closed little bodies, no alpha cards and no wind weights.
* **ORRA-0058_GlassRoofPanel_1x2m**: Iron-barred glazing 1.0 x 2.0 m with lapped panes. Repeats along X and up the slope; the lowest panes hang 22 mm over the lower edge and lap the panel below. Turn the whole panel about X to the roof pitch (15 to 45 degrees). No supporting rafters below: it needs a purlin every 2 m. Glass: use the see-through material, Nanite off and 2 automatic LODs, because one looks through it from below.
* **ORRA-0059_WindowGrille_Bellied**: Bellied iron grille over a 1.00 x 1.30 m opening, let into the wall 70 mm beside it. Leaves room for a flower pot on the sill. Not usable together with outside shutters.
* **ORRA-0060_TransomWindow_Frame**: For a light of 1.12 x 0.45 m above a door. Two fixed fields with crossed bars, tilting sash in the middle.
* **ORRA-0060_TransomWindow_Sash**: Tilts about the X axis by up to 40 degrees, upper edge into the room.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_TernePlate | 2.0 | 2048 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 60 passed clean, 19 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0022_SeamMetalRoof_EndInfill: pivot: origin is 0.190 m outside the bounds
* ORRA-0024_SawtoothRoof_EndEave: pivot: origin is 3.884 m outside the bounds
* ORRA-0031_TimberTruss_QueenPost8m: pivot: origin is 0.050 m outside the bounds
* ORRA-0032_RoofLantern: pivot: origin is 0.011 m outside the bounds
* ORRA-0033_ChimneyStack_Ridge: texel_density: M_BM_LimePlaster: 4x the density its 4.0 m tile implies
* ORRA-0037_TimberGallery_Bay4m: seam_x: all 142 open seam vertices lie within 1 mm of the opposite edge; 3 of 597 capped seam vertices are more than 1 mm from the opposite edge (worst 65.7 mm): ends are closed, so a visible step, not a hole
* ORRA-0038_GalleryScreen_Louvered: pivot: origin is 0.035 m outside the bounds
* ORRA-0041_PlankDoor_Frame: pivot: origin is 0.050 m outside the bounds
* ORRA-0041_PlankDoor_Leaf: pivot: origin is 0.021 m outside the bounds
* ORRA-0042_WarehouseDoor_LeafLeft: pivot: origin is 0.018 m outside the bounds
* ORRA-0042_WarehouseDoor_LeafRight: pivot: origin is 0.018 m outside the bounds
* ORRA-0043_TownDoor_ArchedFrame: pivot: origin is 0.050 m outside the bounds
* ORRA-0043_TownDoor_Leaf: pivot: origin is 0.020 m outside the bounds
* ORRA-0050_ClerestoryWindow: pivot: origin is 0.046 m outside the bounds
* ORRA-0051_RoundWindow_Frame: pivot: origin is 0.104 m outside the bounds
* ORRA-0052_ArchedLeadedWindow: pivot: origin is 0.035 m outside the bounds
* ORRA-0053_CasementWindow_Frame: pivot: origin is 0.045 m outside the bounds
* ORRA-0056_LouverBlind_Frame: pivot: origin is 0.015 m outside the bounds
* ORRA-0060_TransomWindow_Frame: pivot: origin is 0.090 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Tests of the finished FBX files

Both tests are part of the folder and can be repeated: `python fit_test.py` and `python snap_test.py` (they need `bpy`). Reports: `validation/fit_report.json` and `validation/snap_report.json`.

* **Doors and windows in Batch_005 wall openings:** see the table. No frame cuts into the wall face or the stone trim. 0046 and 0049 touch the wall on purpose.
* **Swing:** every moving part was turned or pushed through its range against frame, wall and trim without contact. The plank door also swings freely over the
  platforms and balconies 0035, 0036, 0037, 0039 and 0040.
* **Closed roofs:** 12,000 rays from inside a test house per roof kind; none reached the sky.
* **Walking:** a body 0.72 m wide and 1.92 m tall reaches the floor of 0037, 0039 and 0040 (`validation/walk_report.json`), and gets through an open door on both stairs with a body of 0.60 m.
* **Joints:** repeating roof modules have no holes and a median step of 0 to 2 mm. The 26 mm at the clay roof is the wave of the tiles. The gallery floor meets at an ordinary plank gap of 5 to 8 mm.
* **Loose parts:** `loose_parts.py` looks for parts that hang free in the air. It found real faults that were corrected (grille scrolls, soffit of the lantern, side panels of the display window). What it still names
  is meant to be so: shutter pintles that sit in the house wall, guide rollers on the ground, planks and slates with joints of 3 to 6 mm, the swan neck that ends inside its open hopper, hidden joints of 5 to 14 mm behind parapets and wall plates, and the boarded ceiling of the hip roof, which has no beams above it (65 mm to the next part, not visible). Two meshes with over 130 loose slates or leaves are skipped.
* **Faces turned the wrong way:** none by the orientation test. The stricter face check (`tools/A_building_generator/facecheck.py`) names two of 79 meshes, `ClayGableRoof_Bay4m` (0.12 m2)
  and `ClayGableRoof_GableEnd` (0.06 m2). These are the open tile ends at the bay line, which the next piece covers. With two bays and both ends joined, only slivers of 2 to 6 cm2 under tile laps remain.
* **Neighbours in the same plane** (they would flicker): checked for every roof, stair, door and window in place. What is left are strips of a few square centimetres.

| Frame | Opening (m) | Smallest gap left / right / head / sill (mm) | Smallest gap to stone trim (mm) | Rays that pass through |
|---|---|---|---|---|
| PlankDoor_Frame | 1.12 x 2.24 | 20 / 20 / 20 / floor | 6 | 248 of 52,080 |
| WarehouseDoor_Frame | 2.0 x 2.5 | 21 / 20 / 20 / floor | 5 | 17 of 103,896 |
| TownDoor_ArchedFrame | 1.2 x 2.4 | 20 / 20 / 32 / floor | 7 | 14 of 56,616 |
| StoneDoorFrame_Recessed | 2.0 x 2.5 | built into the wall, no gap by design | - | 527 of 103,896 |
| KitchenWindow | 0.8 x 0.8 | 20 / 21 / 17 / 15 | 3 | 0 of 13,300 |
| DisplayWindow_Canted | 2.4 x 2.15 | overlaps the wall face by design | - | 3 of 107,600 |
| ClerestoryWindow | 0.6 x 2.2 | 20 / 20 / 17 / 15 | 3 | 85 of 27,500 |
| ArchedLeadedWindow | 1.1 x 1.7 | 22 / 21 / 27 / 16 | 4 | 0 of 36,052 |
| CasementWindow_Frame | 1.0 x 1.3 | 21 / 21 / 17 / 16 | 4 | 0 of 27,058 |
| LouverBlind_Frame | 1.0 x 1.3 | 21 / 22 / 17 / 16 | 3 | 6719 of 27,058 |
| TransomWindow_Frame | 1.12 x 0.45 | 22 / 22 / 17 / 16 | 16 | 22 of 10,416 |

The rays that pass go through plank joints and the 3 mm play of sashes, and through the open blades of the louver blind. The gaps around the frames are closed behind by a mortar strip.

## Known weak points

* Nothing here has been seen in Unreal.
* 0046: the jambs are plain. The splay is right, but there is little to see close up.
* 0041: the thumb latch looks rough from less than half a metre.
* 0036: the scroll panel in the railing is small for the width of the balcony.
* 0043 and 0052 need round-headed openings. The arch of the Batch_005 trim is built from straight stones and comes up to 27 mm into the curve; the frames leave room for that.
* 0047 is a surround only. Hang the leaf and frame of 0041 in it.
* 0044 reaches 0.7 m below the street. Cut a hole of 1.04 x 1.30 m into the ground, or keep the leaves shut.
* 0057 has a small fixed planting. Swap in plants of Batch_007 if they should move in the wind.
* The leaves have simple box collision. A leaf that moves in the game needs its own movable actor.
* Long rows of the same roof bay repeat the same tiles. Break them up with 0032, 0033 and 0034.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0023_ShallowHipRoof_End`: the feet of the metal hip rolls are closed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0026_CurvedSlateRoof_GableEnd`: the end of the ridge roll is closed; before, one looked into an open half pipe. Origin, size, connection points, collision and material names are unchanged.
* `0039_TimberStair_QuarterTurn`: the pointed caps of the newel posts now have four sides like the posts; before, they had five. Origin, size, connection points, collision and material names are unchanged.
* `0030_Downspout_SwanNeck`: the two side irons now sit in the rain head; before, they lay in one plane with its sides. The piece is 47 mm narrower across the pipe; origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the rail board of `0045_SlidingDoor_Track` reaches its bracket (11 mm) and the sill board of `0049_DisplayWindow_Canted` lies on its brackets (30 mm). The ends of the shelf in `0049` no longer stick through the slanting panes (3 cm). Origin, module size, connection points, collision and material names are unchanged.
