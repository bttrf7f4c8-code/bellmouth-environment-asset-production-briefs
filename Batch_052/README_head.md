# Batch_052 - Trees and woody vegetation: wind-shaped, water-edge and damaged forms

Catalog rows **ORRA-1661 to 1680** (variant V4, canopy shaped by the wind), **ORRA-2161 to 2180** (variant V5, growth at the water's edge) and **ORRA-2661 to 2680** (variant V6, sparse and damaged,
but alive): 60 plants. With Batch_007 (`ORRA-0161` to `0180`) and Batch_030 (`0661` to `0680`, `1161` to `1180`) every tree of the catalog now has six forms.

None is a scaled or mirrored copy. Every skeleton was grown again with its own trunk, crown space and history. Bark, leaves and the shared leaf atlas are those of Batch_007, so all sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
All directions are Blender axes. The FBX import mirrors Y, so a yaw in Unreal has the opposite sign.

* **Wind trees (`1661` to `1680`): the wind blows along local +X, towards the fixed sun.** Every plant on one coast must point the same way: turn +X to the sun and vary the yaw by no more than 15 degrees.
  Only the hedge `1680` is different: there the wind blows across the module, along +Y.
* **Water trees (`2161` to `2180`): the water lies on the -Y side and the edge of the bank is y = 0, its top z = 0.** This applies to `2161`, `2166`, `2167`, `2168`, `2170`, `2171`, `2172` (a rock edge), `2174` and `2180`.
  The other eleven stand in or next to water and turn freely (`2176` and `2177` follow their stream); their notes give the water level.
* **Damaged trees (`2661` to `2680`)** turn freely, except `2674` (+X to the sun) and the hedge.
* **Pivot** at the middle of the trunk on the ground, stem about 0.3 m deeper, unless the asset table says otherwise.
* **Wind data** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The bend of the wind trees is modelled; the material should only make the tips tremble.
* **Collision:** trunks, heavy limbs and walls only. Leaves, twigs, ropes and hanging curtains never block.

## Where they belong
| Place | Pieces |
|---|---|
| Ridge, headland, open coast | `1661` oak that arches over a path, `1662` half-crown oak, `1664` creeping pine, `1665` flag spruce, `1672` conifer mat, `1674` one-wing tree, `1677` blown-out roots, `1679` bowed birch (it and `1661` serve as gates over a path) |
| Farm and garden on a windy slope | `1666` fruit tree behind a stone ring, `1680` wedge hedge, `1663` tied sapling, `1668` shorn tree, `2666` bolted fruit tree, `2680` hedge with a patched gap |
| Quay, canal, street | `1667` stayed pollard, `2167` canal pollard with burst coping, `2667` old pollard filled with stones |
| River bank | `2161` oak with a swimming rope, `2168` boughs that touch the water, `2170` willow that lies and grows on, `2171` red-root thicket, `2174` level trunk, `2180` living willow bank protection, `2176` trunk bridge, `2177` root weir |
| Pond, bog, tidal inlet | `2169` drowned snag, `2178` stump island, `2165` two tipping spruces, `2173` tree with knee roots, `2179` birch on a hummock, `2164` pine on stilt roots |
| Flood meadow | `2162` oak with the mark of the last flood, `2163` seedlings on a drift log |
| Old wood | `2662` stag-headed oak with a cable, `2669` ivy snag with one living branch, `2665` spruce with new tops, `2670` willow shell, `2673` tree with stripped bark, `2676` fallen tree in leaf, `2677` roots on a path, `2678` stump with a living rim |
| After a storm | `2661` split oak, `2668` tree with a fresh tear and the limb below it, `2674` hanging crown, `2675` torn twig, `2679` birch with a hanging top, `2671` broken shrub |

## Pieces that fit together
* `1675` (streaming branch) is a branch of `1666`; `2175` (drooping bough) of `2166`; `2675` (torn twig) belongs into `2666` or `2668`.
* `1677` takes a trunk of 0.30 to 0.37 m radius at (0.12, 0, 0.83), `2677` one of 0.28 to 0.34 m at (0, 0.98, 0.42), `2177` two of 0.25 to 0.31 m. The dark tops of these seats are meant to be covered.
* `1680`, `2180` and `2680` are 2 m modules along X. `2680` joins `0180` and `0680`.
