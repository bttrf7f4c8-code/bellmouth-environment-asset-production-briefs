# Batch_050 - Terrain: wet, sun-dried and broken-off forms

Catalog rows **ORRA-1621 to ORRA-1640** (variant V4, wet shaded erosion form), **ORRA-2121 to ORRA-2140** (variant V5, dry exposed sun-facing weathering) and **ORRA-2621 to ORRA-2640** (variant V6, fractured
broken-off natural form): 60 terrain rows, 69 meshes. They belong to the terrain sets `ORRA-0121` to `0140` (Batch_002) and `0621` to `0640`, `1121` to `1140` (Batch_032).

None is a recoloured copy. Each row has a cause that can be read in its shape:

* **Wet, in the shade (16xx):** springs, seeps and slow streams. Lime curtains and rim pools, soaked turf that creeps, washed-out pipes in the silt, sedge humps, moss on the drip lines.
* **Dry, on the sun side (21xx):** salt and wind. Honeycomb hollows, a table rock on a thin stem, earth pillars under cap stones, curled mud plates, dried water lines, salt pans, silver driftwood.
* **Broken (26xx):** something has come down. Fresh pale scars with the fallen piece in front of them, a roof slab that rests on one side, toppled columns, a slipped mound, a breached bank, a fallen arch.

On a world whose sun never moves, a hill has a wet side and a dry side for good. Use 16xx on faces turned away from the sun, 21xx on faces turned to it, and 26xx rarely, as a landmark or an obstacle.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## What joins what
| Family | Straight module (Batch_002) | Wet | Dry | Broken |
|---|---|---|---|---|
| Cliff, 6 m high, 8 m long | `0121`, `0128` | `1621` seep, `1628` spring cave | `2121` honeycomb, `2128` window cave | `2621` scar, `2628` cave with fallen roof |
| River bank, 6 m long | `0126` | `1626` slump | `2126` nest holes | `2626` dropped blocks |
| Terraces, 8 m long | `0130` | `1630` seeps and lobes | `2130` zigzag track | `2630` breach with ramp |
| Terrace end, joins x = 8 of `0130` | `0139` | `1639` stream over sills | `2139` rock rib | `2639` natural stair |
| Gully wall, 6 m, 1.05 to 3.4 m high | `0138` | `1638` stepped notch | `2138` earth pillars | `2638` slip with tongue |
| Shingle bank, 8 m long | `0133` | `1633` seep channel | `2133` high crest | `2633` breach |
| Wave-cut shelf, 8 m long | `0137` | `1637` undercut | `2137` salt pans | `2637` fault |
| Clay tile, 4 x 4 m, repeats on all sides | `0135` | `1635` after rain | `2135` curled | `2635` pushed up |

Pieces of one family fit in any order, also between the wet, dry and broken versions. The ends are fitted to the outline of the Batch_002 module (`weld.py`, outlines in `end_profiles.json`). 69 joints were measured on the exported files: 53 fit within 10 mm (most of them exactly), the wave-cut shelves are up to 21 mm apart. The shingle banks have loose stones at their ends: 95 % of the outline fits within 6 cm, single stones are up to 11 cm off. Lay a few pebbles over those joints.
The three clay tiles each repeat with themselves, but their crack patterns differ, so do not butt different clay tiles together.

Everything else stands alone and needs no partner.

## Rules for this set
* **Pivot** is on the ground the player walks on, z = 0, and at the start of the run for modules (x = 0). Rock and soil go 0.25 to 1 m deeper, so small slopes do not show a gap.
* **Fronts face -Y** (Unreal: +Y). To the left of a run lies x = 0.
* **Water is not part of the meshes.** The notes of each row give the height for a water plane, for example `1628` z = 0.12, `1636` z = -0.32, `1637` about z = -0.72.
* **Hollows** (`1634`, `1636`, `2134`, `2136`, `2634`, `2636`) lie below z = 0. Cut or lower the landscape under them; `2636` needs 2.1 m.
* **`2628`** is open to the cliff top: open the landscape above the shaft as well.
* **Backdrops** `1640`, `2140` and `2640` have no collision and must stay at least 1 km away.
