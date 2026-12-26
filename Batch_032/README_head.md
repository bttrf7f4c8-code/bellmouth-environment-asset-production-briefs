# Batch_032 - Terrain: compact near-path and broad forms

Catalog rows **ORRA-0621 to ORRA-0640** (variant V2, compact form beside a path) and **ORRA-1121 to ORRA-1140** (variant V3, broad slope or extended formation): 40 terrain pieces.
They are the small and the large sister of the terrain set `ORRA-0121` to `0140` (Batch_002) and use the same rock, soil and turf materials.

None is a scaled copy. The compact pieces are made for the edge of a path, where a body stands half a metre away: steps, seats, a one-person cell, a sunken track. The broad pieces add something that only makes
sense at that size: a cliff with a buttress, a boulder one can walk through, a cave with two mouths, a slope with a zigzag path, a river bend, the closed end of a gully.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## What joins what
| Family | Straight module (Batch_002) | Compact | Broad |
|---|---|---|---|
| Cliff, 6 m | `0121` 8 m, `0128` cave | - | `1121` 16 m with buttress, `1128` twin cave, 8 m: same end profile, any order |
| Cliff, 3 m | - | `0621`, `0627`, `0628`, 4 m each: same end profile, any order | - |
| River bank | `0126` 6 m | `0626` 1 m high, 3 m long (its own profile) | `1126` bend, 45 degrees, both ends as `0126` |
| Terraces | `0130`, `0139` | `0630`, `0639`: 0.35 m ledges (their own profile) | `1130` four terraces with a path = two `0130` stacked; `1139` corner, both ends as `0130` |
| Gully | `0138` wall | `0638` cheek of a sunken path | `1138` closed end; joins the high ends of `0138` on both sides |
| Tiles | `0133`, `0135`, `0137` | `0633` 2 m, `0637` 4 m | `1125`, `1133`, `1137` 8 m along X; `1135` 8 x 8 m on all sides |

The ends of `0627`, `1121`, `1126`, `1128`, `1130`, `1138` and `1139` are fitted to the outline of the older module they join (`weld.py`, outlines in `end_profiles.json`): 95 % of each outline lies within 3 mm
of its partner, single corners up to 11 mm, the rear upper edge of the caves up to 2 cm. Measured in the FBX files with `tools/seam_check`; the list is in `validation/joints.txt`.

Everything else stands alone and needs no partner.

## Rules for this set
* **Pivot** is on the ground the player walks on, z = 0, and at the start of the run for modules (x = 0). Rock and soil go 0.25 to 1 m deeper, so small slopes do not show a gap.
* **Fronts face -Y** (Unreal: +Y). To the left of a run lies x = 0.
* **Water heights** as in the harbour set: `1137` is built for high water at z = -0.9 and low water at -2.0; `0637` for mean water at -0.45. The hollow `1136` takes a water plane at -0.42, the channel in `1135` one at -0.17.
* **Hollows** (`0631`, `0634`, `0635`, `0636`, `1135`, `1136`) lie below z = 0. Cut or lower the landscape under them.
* **Mirroring:** `0638` and `0639` may be mirrored with scale X = -1 for the other side.
* **Backdrops** `0640` and `1140` have no collision and must stay far away: 250 m and 1.5 km.
