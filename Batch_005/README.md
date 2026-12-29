# Batch_005 - Modular town architecture

Catalog rows **ORRA-0001 to ORRA-0020** (variant V1, `P1_Map_Core`): 20 assets, no alternates. Four wall panels, two corners,
an arcade bay, an archway, a stair tower and eleven building shells for Bellmouth.

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Grid 0.5 m. Every module end and every building footprint lies on it. Storey height of the kit is 3.0 m, bays are 4.0 m.
* **Walls** start at x = 0 and run along +X. The street face is y = 0 and looks to -Y (Unreal: +Y); the body goes back into the building.
  z = 0 is the **floor**, not the street: the street is expected at z = -0.15 for 0006, 0007, 0009, 0011, 0013, 0016, 0017, 0019 and 0020.
* `ORRA-0004` hangs below z = 0: its top is the floor level. Put it under 0001-0003 and sink it into the ground.
* `ORRA-0005` and `ORRA-0006` turn the street by 90 degrees. The next wall starts at (2, 2) or (4, 4), turned +90 degrees in Blender,
  that is **-90 degrees of yaw in Unreal**.
* `ORRA-0007` is a **one-storey ground-floor shell**, as in its catalog row. Copies stand side by side every 4 m. See the next section for what goes on top.
* `ORRA-0017` repeats every 4 m and ends in the middle of a pier. Close both ends of a row with a wall or `ORRA-0018`.
* `ORRA-0019` stands with its blind west side against a building and opens to it at z = 3.0 and z = 6.0.
* `ORRA-0010` is made for a slope: ground 1.15 m below the floor in front, 0.75 m above it at the back.
* Connection points (wall ends, door thresholds, next storey) are in `manifest.json` under `snap.connections`: position in metres
  and the direction pointing out of the piece. `tools/A_building_generator/connection_diagram.svg` shows them to scale.

## ORRA-0007: what goes on top
The shell ends at z = 3.0 with a board floor, levelled wall heads and an open stair hole. The footprint is 4 x 8 m.
* **Roof straight on top:** the 4 m roof bays of Batch_008 (`ORRA-0021` clay gable, for example) are drawn for the same 4 x 8 m plan with their z = 0 on the
  wall head. Placed at (0, 0, 3.0) with the same rotation as the house it looks right, but under the clay roof the slope is **too low above the stair: a player
  cannot get into the attic** (an earlier version of this text said the opposite; that was wrong). For a usable attic put `ORRA-0021_ClayGableRoof_AtticWall4x8` at
  z = 3.0 and the roof with its gable ends at z = 3.75. The curved roof `ORRA-0026` has enough headroom without that ring. Tested in Batch_008 (`fit_test.py`).
* **Upper floor first:** put a 4 m panel (`ORRA-0001`, `0002` or `0003`) at (0, 0, 3.0) as the front, and one at (4, 8, 3.0) turned 180 degrees as the back. The roof
  bay then goes to z = 6.0. The party walls are hidden by the neighbours; at the free end of a row, two panels are needed on that side. These panels have
  **no window openings**, so a real upper storey with windows is not part of this batch.
* **Do not stack a second 0007.** It has foundations down to z = -0.55, a doorstep and a street door.

## Sizes
All walls: rubble, plaster and brick **0.30 m**, timber frame **0.20 m**, boards **0.16 m**, partitions **0.12 m**. Kit bay **4.0 m**, kit storey **3.0 m**.
Openings are width x height **in the wall**. The clear passage is 0.16 m narrower for a single door and 0.21 m narrower for a double door (frame and open leaf).
Roofs without a stated overhang have 0.38 m at the eaves and 0.22 m at the gables.

| Piece | Plan (m) | Walls, bottom to top | Storey heights (m) | Roof | Doors and passages (m) | Windows and hatches (m) |
|---|---|---|---|---|---|---|
| 0001 / 0002 / 0003 | 4.0 run | rubble / plaster / frame | 3.0 | none | none | none |
| 0004 | 4.0 run | brick, 0.34 thick | 1.0 below floor | none | none | air vent 0.32 x 0.15 |
| 0005 | quarter circle, r = 2.0 | stone 0.30 | 3.0 | none | none | 0.72 x 1.23 |
| 0006 | 4 x 4, corner cut 1.5 | rubble, plaster | 3.0 + 3.0 | none | 1.40 x 2.62 arched; balcony 1.10 x 2.28 | shop 1.60 x 1.75; 1.20 x 1.40; 1.05 x 1.40 |
| 0007 | 4 x 8 | plaster | 3.0 | none | 1.15 x 2.25; 1.12 x 2.20 | 1.00 x 1.35; 0.95 x 1.15 |
| 0008 | 6 x 5.5, net store 2.5 x 3.5 | rubble, plaster; boards | 3.0 + 3.0; 2.6 | gable 42 deg slate; lean-to 20 deg shingle | 1.15 x 2.25; 1.80 x 2.20 | 0.80-1.10 x 1.10-1.25 |
| 0009 | 8 x 9 | rubble, plaster, plaster | 3 x 3.1 | hip 34 deg clay, eaves 0.55 | 1.70 x 2.60; 1.15 x 2.25; gallery 1.20 x 2.35 | shop 2.20 x 1.85; 0.90-1.05 x 1.20-1.50 |
| 0010 | 7.5 x 5, lean-to 2.4 x 3.4 | rubble | 2.8; 2.4 | gable 44 deg clay, eaves 0.42; lean-to 22 deg | 1.15 x 2.25 | 0.80-1.10 x 0.70-1.20 |
| 0011 | 6 x 9, chancel 3.8 x 2.8 | rubble | 4.0; 3.2 | gable 52 deg slate, eaves 0.28 / 0.24 | 1.80 x 3.00 arched; chancel arch 2.20 x 2.90 | 0.75 x 2.10; 0.80 x 1.50; 0.60 x 1.20 |
| 0012 | 12 x 9, arcade 2.4 deep | rubble, plaster | 2 x 3.8 | hip 30 deg copper, eaves 0.65 | 1.90 x 2.90; 1.15 x 2.25 (both closed) | 1.00-1.40 x 1.40-2.50 |
| 0013 | 10 x 14 | brick | 2 x 3.6 | gable 33 deg slate, eaves 0.35, gable 0.12 | 2.50 x 2.95; 2.00 x 2.70 | 1.00 x 1.10-1.20; hatches 1.80 x 2.10, 1.60 x 1.90 |
| 0014 | 5 x 7 | boards | 2.5 | gable 50 deg shingle, eaves 0.62 | 1.16 x 2.20 | hatch 1.10 x 1.25 |
| 0015 | 6.5 x 5 | boards | 2.7 | gable 26 deg copper, eaves 0.55 | 1.15 x 2.25; 1.12 x 2.25 | 0.90-1.20 x 1.00-1.20 |
| 0016 | 14 x 6 | rubble, plaster, plaster | 3 x 2.9 | gable 30 deg clay, eaves 0.50 | passage doors 1.90 x 2.55; flats 1.12 x 2.20 | 0.90-1.00 x 1.10-1.25 |
| 0017 | 4.0 run, 3.0 deep | arcade wall 0.46, back wall 0.30 | 4.0 | none | arch 3.20 x 3.15 | none |
| 0018 | 4.0 x 1.0 | dressed stone | none | none | arch 2.40 x 3.20 | none |
| 0019 | 3.5 x 3.5 | rubble, rubble, plaster | 3 x 3.0 | hip 46 deg slate, eaves 0.42 | arch 1.06 x 2.45; upper 1.06 x 2.15 | 0.50-0.95 x 1.00-1.25 |
| 0020 | 12 x 16 | open, timber posts on stone feet | eaves 3.6 | 32 deg clay, eaves 0.75, raised middle | open on four sides | none |

## Enterable or closed
| Enterable | Walk-through, no rooms | Closed or facade only |
|---|---|---|
| 0007, 0008, 0009, 0010, 0011, 0013, 0014, 0015, 0016, 0019 | 0017, 0018, 0020 | 0001-0005; 0006 (open back, corner door open); 0012 (only the arcade is open) |

Open doors are modelled open and fixed. They are not separate meshes, so they cannot be animated. Rooms are bare: floors, stairs,
partitions and roof timbers, no furniture and no lights. Attics are closed unless the notes say otherwise.

## Light and weather
The buildings are designed for the fixed low sun from the front right (-Y and +X in Blender). These sides carry the louvred shutters,
timber hoods and galleries. The other two sides have plain plank shutters, smaller openings, more moss and more damp. **Do not
turn a shell by 180 degrees**, or the shade side ends up in the sun.
Wetness, moss and grime are vertex colours (R, G, B). Brightness from stone to stone is kept small: channel A stays between 0.35 and 0.65.

## Materials beyond the shared list
The master material in `shared/UNREAL_IMPORT.md` covers everything except these three points:
* **Painted timber** (`M_BM_PaintedTimber_*`): the ORM blue channel is a **paint mask**, not metal. Set Metallic to 0 and multiply the
  base colour by the tint only where the mask is white: `C0 = C0 * lerp(1, Tint, ORM.b)`.
* **Tinted plaster and dark copper** (`M_BM_LimePlaster_*`, `M_BM_CopperPatina_Downpipe`): same textures as the base material, base colour multiplied by the tint
  everywhere.
* **Glass** (`M_BM_Glass*`, no textures): use an opaque, dark, glossy material (base colour about 0.02, 0.03, 0.035, roughness 0.12). That keeps the
  mesh fully opaque for Nanite. Rooms are then not visible through the panes.

| Instance suffix | Tint (linear RGB) |
|---|---|
| HarborBlue / OxideRed | 0.115, 0.20, 0.27 / 0.255, 0.082, 0.058 |
| SageGreen / Cream | 0.20, 0.27, 0.17 / 0.80, 0.72, 0.55 |
| Ochre / Rose / SeaGrey (plaster) | 0.90, 0.72, 0.50 / 0.86, 0.64, 0.56 / 0.68, 0.77, 0.79 |
| Downpipe (gutters and downpipes, base `M_BM_CopperPatina`) | 0.44, 0.31, 0.235 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0001_RoughLimestoneWall | primary | 4 x 0.34 x 3 | 4 x 0 x 3 | 30,121 | 1 | start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 |
| ORRA-0002_LimePlasterWall | primary | 4 x 0.38 x 3 | 4 x 0 x 3 | 12,720 | 2 | start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30, plinth projects 45 mm |
| ORRA-0003_TimberFrameWall | primary | 4 x 0.23 x 3 | 4 x 0 x 3 | 2,807 | 1 | start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20 |
| ORRA-0004_BrickFoundationWall | primary | 4 x 0.4 x 1 | 4 x 0 x 0 | 15,476 | 1 | start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = -1.0 and y = 0.34 |
| ORRA-0005_CurvedCorner | primary | 2.05 x 2.04 x 3.25 | 2 x 2 x 3 | 16,362 | 11 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 2 facing +X, starting at y = 2 |
| ORRA-0006_ChamferedCorner | primary | 4.61 x 4.61 x 6.51 | 4 x 4 x 6 | 23,508 | 18 | (0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.15; the side-street face is x = 4 facing +X and ends at y = 4 |
| ORRA-0007_NarrowRowhouse | primary | 4.01 x 8.77 x 4.56 | 4 x 0 x 3 | 17,792 | 21 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0008_FishermansHouse | primary | 9.99 x 6.66 x 10.1 | one-off | 63,846 | 36 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0009_MerchantHouse | primary | 10.01 x 10.74 x 15.09 | one-off | 156,580 | 56 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0010_HillsideCottage | primary | 10.93 x 7.72 x 7.88 | one-off | 80,726 | 31 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0011_StoneChapel | primary | 7.37 x 12.28 x 10.82 | one-off | 91,925 | 36 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0012_CouncilHall | primary | 13.59 x 10.59 x 14.38 | one-off | 120,655 | 47 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0013_HarborWarehouse | primary | 10.99 x 16.5 x 11.2 | one-off | 128,612 | 37 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0014_RaisedGranary | primary | 6.45 x 9.15 x 7.01 | one-off | 40,248 | 25 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0015_PierDwelling | primary | 8.22 x 11.3 x 8 | one-off | 35,668 | 39 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0016_CourtyardApartments | primary | 14.88 x 8.33 x 12.05 | one-off | 178,716 | 83 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0017_ArcadeBay | primary | 4 x 3.1 x 4.51 | 4 x 0 x 0 | 16,678 | 14 | start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.15 |
| ORRA-0018_MasonryArchway | primary | 4.18 x 1.39 x 5.02 | 4 x 1 x 0 | 32,468 | 15 | left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5 |
| ORRA-0019_StairTower | primary | 4.14 x 4.7 x 11.82 | 3.5 x 3.5 x 3 | 39,646 | 42 | front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level |
| ORRA-0020_MarketHall | primary | 13.79 x 16.83 x 9 | one-off | 142,214 | 45 | front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -0.15 |

### Notes per asset

* **ORRA-0001_RoughLimestoneWall**: Solid wall, no opening. Repeats every 4 m along +X and stacks every 3 m. One stone per course bridges the joint, so there is no straight seam. Street face is modelled stone by stone; the back is a flat coursed-rubble surface.
* **ORRA-0002_LimePlasterWall**: Solid wall, no opening. Repeats every 4 m along +X. The two spalls and the repair patch repeat with it: do not run more than two in a row without 0001, 0003 or an opening between them. Street level only (stone plinth and drip course).
* **ORRA-0003_TimberFrameWall**: Solid wall, no opening. Repeats every 4 m along +X and stacks every 3 m. Each panel carries one half post at both ends; two panels side by side give the usual double post with a joint down the middle. Set it on 0004 or on a stone storey, never straight on wet ground.
* **ORRA-0004_BrickFoundationWall**: Foundation wall under 0001 to 0003: sink it into the ground so that about 0.15 to 0.6 m shows. English bond, every brick is geometry; two stepped footing courses, limestone capping with a drip, one cast-iron air vent per 4 m. Damp and moss are painted from the foot upwards.
* **ORRA-0005_CurvedCorner**: Quarter-round corner, outer radius 2.0 m, inner radius 1.7 m, barred window that does not open. Joins 0001 to 0003 at both ends; the outgoing wall is the same panel turned +90 degrees (Blender) and placed at (2, 2). Stacks every 3 m, but only the ground floor should keep the guard stone.
* **ORRA-0006_ChamferedCorner**: Two-storey corner facade, NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof. The ground-floor corner doors stand open (1.30 x 2.17 m clear, plus the arched light above); the balcony door above is closed.
* **ORRA-0007_NarrowRowhouse**: Enterable. Ground floor only, as the catalog row asks: one storey of a terrace, 4 x 8 m, with an open stair. The top at z = 3.0 is a board floor with levelled wall heads: wall panels for an upper floor or a 4 m roof bay stand on it. Do not stack a second copy, it has foundations and a street door. Side walls are blind party walls: rows repeat every 4 m. No roof of its own.
* **ORRA-0008_FishermansHouse**: Enterable. Two floors, inner timber stair, net store with double doors on the side, hoist beam on the west gable. Attic closed.
* **ORRA-0009_MerchantHouse**: Enterable. Shop floor, two upper floors, inner stair through all levels, louvred loggia on the sun side. Attic closed; the balcony door is closed. About 157k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0010_HillsideCottage**: Enterable. For a slope: ground 1.15 m below the floor at the front (y = 0) and 0.75 m above it at the back (y = 5). The plinth steps with the slope and reaches 0.4 m below grade. One room plus a lean-to store that has no door to the house. Attic closed.
* **ORRA-0011_StoneChapel**: Enterable. Nave with open roof trusses and a chancel behind a stone arch, no furniture. The half-sun emblem is an original motif and stands for no real faith.
* **ORRA-0012_CouncilHall**: Closed shell, NOT enterable. Only the arcade on the street side can be walked through (2.4 m deep). Windows have dark backing right behind the glass. About 121k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0013_HarborWarehouse**: Enterable. Two floors on timber posts, stair at the back left, double doors front and back. Loft hatches and hoists are fixed. About 129k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0014_RaisedGranary**: Enterable. One room on twelve staddle stones, 0.95 m above ground. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.
* **ORRA-0015_PierDwelling**: Enterable. Floor 2.7 m above the sea bed or beach (piles go to z = -3.4; water line painted at z = -1.7). Deck on two sides, timber flight down to z = -2.7. Copper drip edge without downpipes.
* **ORRA-0016_CourtyardApartments**: Enterable. Three floors with partitions, inner stair in the west room, two timber access galleries on the yard side (+Y). Street door front, yard doors on every level. About 179k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0017_ArcadeBay**: Walk-through. Repeats every 4 m along +X; each bay ends in the middle of a pier, so the first and last pier of a row need a wall or 0018 against them. Passage 2.2 m wide and 3.2 m to the beams; arch 3.2 m wide, 3.15 m at the crown. Top at z = 4.0 is a copper-covered terrace or the base for a storey.
* **ORRA-0018_MasonryArchway**: Walk-through. Free-standing or between two walls. Clear opening 2.4 m wide, 2.0 m to the springing, 3.2 m at the crown; four iron pintles are ready for a gate (no gate included). Finished on all four sides.
* **ORRA-0019_StairTower**: Enterable. Stone stair round a solid newel, two full turns, lookout room on top. The west side is a party side: two openings, 1.06 x 2.15 m, at z = 3.0 and z = 6.0 lead into the building next to it. Without a building there they open into the air.
* **ORRA-0020_MarketHall**: Open on all four sides, walk-through. Nave 3.0 m clear between the inner posts, aisles about 3.3 m, 3.2 m under the tie beams. No stalls included. Four main ties sit on stone-footed posts every 3.8 m; the louvred lantern is a real opening in the roof. About 142k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Ochre | 4.0 | 2048 px | 0.9 x 0.72 x 0.5, everywhere |
| M_BM_LimePlaster_Rose | 4.0 | 2048 px | 0.86 x 0.64 x 0.56, everywhere |
| M_BM_LimePlaster_SeaGrey | 4.0 | 2048 px | 0.68 x 0.77 x 0.79, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 20 passed clean, 0 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.


## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows the sunny front, `<name>_rear.png` the back, usually the shaded side (exposure raised). The white figure is 1.75 m tall, the cube 1 m.
`_assembly_walls.png` and `_assembly_street.png` place pieces only by their connection points and show that the ends meet.

## Rebuild
`python generator.py --previews` rebuilds everything in this folder. The shells come from the JSON files in `specs/`; `building_generator.py` and the
`orra_arch_*.py` files are copies of `tools/A_building_generator`, whose README lists every key. Change a spec and the seed to get another house.

## What was measured
On the finished meshes of the shells: no triangle and no collision hull reaches into a door or passage, clear sizes of at least 0.95 x 2.10 m, inner and
outer wall skin at the stated thickness, a walking surface at every floor height, roof over the whole footprint, stairs with 0.155-0.195 m rise.
All faces point outward (`validation/orientation_report.json`), also single faces checked from both sides with `tools/A_building_generator/facecheck.py`; no two
parts overlap in the same plane by more than 0.05 m2 per building, so nothing large should flicker.

A body of 0.36 m radius and 1.92 m height walks from the street through every open door and up every stair of the ten enterable pieces, once against the collision
hulls and once against the visible surface. It reaches every floor (`validation/walk_report.json`, tool: `tools/Q_walk_check`). The first version of this batch failed
that test in seven houses; the stairs were rebuilt. It is a grid test, not a replacement for a walk with the real character in Unreal.

`tools/view_check.py` looks for surfaces seen from behind. It reports 0012, 0013, 0014 and 0016 because some of its rays start inside closed attics or walls. From places a
player can reach, at most 0.005 % of the rays meet the back of a surface.

## Known weak points
* **Triangle counts:** 0009, 0012, 0013, 0016 and 0020 are above 100,000. Roof tiles, corner stones and jamb stones are single modelled pieces. Fine for Nanite,
  too heavy without it. There are no manual LODs.
* **Repetition:** the plaster panel 0002 shows its patches again every 4 m. The rubble of the shells is a texture on a slightly uneven sheet, not single stones as in
  0001: right next to 0001 the difference is visible. Use 0001 where players come close.
* **Family likeness:** 0008 to 0013 share the same window, shutter, hood and gutter designs. That is meant to look like one town, but a street of only these will look uniform.
* **0004** needs to be sunk into the ground; its footing is not made to be seen.
* **0006** is a facade: open at the back, no floor slab, no roof.
* **0007** is a ground floor only. This batch has no upper storey with windows for it, and the roof bays come with Batch_008 (not yet tried together).
* **0012** cannot be entered; the windows show dark backing, not rooms.
* **0014:** the steps stop 0.38 m short of the door on purpose. The test body crosses the gap; a character with less than 0.20 m radius would fall in.
* **0019** needs a building on its west side; its upper doors open into the air without one.
* **Interiors** are bare and need light in Unreal: with the low sun alone they are very dark. Doors do not move.
* **Winding stair** in 0019: 1.05 m wide with triangular corner steps. Collision follows the steps; walking feel is untested.
* **Collision** is a simple hull per wall section. Shutters, hoods, signs and railings' balusters are only roughly covered or not at all.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0005_CurvedCorner`: the open edge between the wall skin and the end jambs is closed, and faces that lay in one plane there are gone. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0012_CouncilHall`: in the open arches of the ground floor a strip of stone lay in the same plane as the paving and showed through it. The strip is gone. Origin, size, connection points, collision and material names are unchanged.
* `0009_MerchantHouse`, `0012_CouncilHall` (both on the roof lantern) and `0019_StairTower`: the spike on the top of the roof now stands on a small metal boot that covers the ends of the four hip rolls; before, there were black gaps around its foot. Origin, size, connection points, collision and material names are unchanged.
* The thirteen houses `0006` to `0017` and `0019`: the irons of the open shutters lie on the shutters (they stood up to 26 mm in front of them), the railings round the stair openings reach their corner posts (15 to 35 mm short), the door rings hang in a staple, the hook of `0017_ArcadeBay` hangs from the ceiling joist, the bell of `0012_CouncilHall` from a yoke in its turret, and its hip rolls end on the roof. The windows in the thin boarded walls sat 17 to 20 mm behind the inside of the wall with an open joint round the frame; a timber strip on the inside now touches wall and frame (`0015_PierDwelling`). The bearers of `0014_RaisedGranary` reach the floor joists (8 to 11 mm below them before). Origin, module size, connection points, collision and material names are unchanged.
