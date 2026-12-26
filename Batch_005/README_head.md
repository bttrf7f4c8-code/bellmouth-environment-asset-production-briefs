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
