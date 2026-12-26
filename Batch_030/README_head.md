# Batch_030 - Trees and woody vegetation: young and old forms

Catalog rows **ORRA-0661 to ORRA-0680** (variant V2, young or compact form) and **ORRA-1161 to ORRA-1180** (variant V3, old broad-branching form): 40 plants.
They are the young and the old sister of every tree in Batch_007 (`ORRA-0161` to `0180`).

None is a scaled copy. Every skeleton was grown again with its own trunk, its own crown shape and its own story: planted, staked, trained on wires, cut to the ground and sprouting again;
or hollow, propped, lying on one arm, split by its own weight. Bark, leaves and the shared leaf atlas are those of Batch_007, so the sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
* **The light comes from one side, always.** Trees that react to it (`0661`, `0674`, `1161`, `1174`, `1164`) lean along local +X. Turn +X towards the fixed sun, and vary the yaw by no more than about 20 degrees.
  All other trees can be turned freely.
* **Pivot** at the middle of the trunk on the ground, stem about 0.3 m deeper. Exceptions are in the asset table: hedges (start of the 2 m module), twig and bough (cut end), lying trunks (middle).
* **Wind** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The material recipe is in `UNREAL_IMPORT.md`.
* **Collision:** trunks and heavy limbs only. Leaves, twigs and hanging curtains never block.

## Where they belong
| Place | Young or compact | Old or broad |
|---|---|---|
| Cliff edge, headland | `0661` low wedge, `0664` dune pine, `0672` cushion | `1161` lying oak, `1164` rock pine, `1172` creeping conifer |
| Garden, orchard, yard | `0663` planted oak in a woven guard, `0666` espalier on wires, `0680` low hedge | `1163` low-forked oak, `1166` fruit tree on props |
| Street, square | `0667` staked street tree, `0668` three-stem umbrella | `1167` giant pollard, `1168` meeting tree, 13 m roof of leaves |
| River bank | `0670` upright willow, `0671` silt willow, `0677` hanging roots | `1170` split willow with a room under it, `1171` thicket of 27 stems, `1177` stilt roots |
| Wood, slope | `0665` cone spruce, `0673` twin trunk, `0679` three-stem birch | `1165` ridge spruce with two tops, `1173` seven layers, `1179` hanging birch |
| Open field | `0662` slim oak, `0674` light seeker | `1162` hollow giant oak, `1174` propped light seeker, `1180` laid hedge |
| Dead wood | `0669` snapped trunk with nest hole, `0676` broken pale trunk, `0678` coppice stump | `1169` forked dead giant, `1176` uprooted giant, `1178` hollow stump |

One old tree is a landmark: use each V3 tree once per district and fill up with the young ones and Batch_007.
