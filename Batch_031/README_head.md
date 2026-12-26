# Batch_031 - Understory: young and full-grown forms

Catalog rows **ORRA-0681 to ORRA-0700** (variant V2, young, single or thinly spread) and **ORRA-1181 to ORRA-1200** (variant V3, full-grown, dense or old): 40 plants and ground covers.
They are the young and the old sister of every plant in the ground-cover set of Batch_007 (`ORRA-0181` to `0200`).

None is a scaled copy. A young plant grows in another place and in another way than an old one, so each piece has its own build: grass in a paving joint and a tussock on a raised foot;
one fern in a wall joint and a fern on its own trunk; three seedlings and a closed meadow. Leaves use the shared atlas of Batch_007, so the sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
* **The light comes from one side, always.** `0692`, `0693`, `0694`, `1192`, `1193` and `1194` turn their flowers a little to local +X. Turn +X towards the fixed sun, with about 20 degrees of freedom.
* **Pivots:** most plants stand on z = 0 with stems 2 to 5 cm deeper. Wall plants (`0685`, `0690`, `0696`, `1196`, `1198`) have the wall face at y = 0, facing -Y (Unreal: +Y). `1188` hangs over the front edge of a wall top.
  `0688` belongs into an inner corner. `0686` and `1186` have z = 0 at the waterline. `0697` winds round a post of 12 cm that is not included. `1197` lies on a rail 0.95 m high.
* **Wind** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The material recipe is in `UNREAL_IMPORT.md`.
* **Collision** only where a body would really be stopped: `1181`, `1184`, `1185` (foot or trunk), `1190` (stone), `1195` (thorns), `1197` (stem), `1199` (low heap). Everything else can be walked through.

## Where they belong
| Place | Young or thin | Full-grown or old |
|---|---|---|
| Paving, steps, walls | `0681` joint grass, `0685` wall fern, `0688` corner creeper, `0689` joint moss, `0690` lichen skin | `1188` flower cascade, `1196` ivy wall, `1197` wisteria on a rail, `1198` leaf drift |
| Shade, ravine, wood | `0684` heart plant, `0699` spruce twigs, `0700` seep | `1184` giant leaves, `1185` fern on a trunk, `1189` moss carpet, `1199` storm wood |
| Water edge | `0682` runner shoots, `0686` thin reeds | `1182` plume grass, `1186` closed reed bed, 2 m module |
| Dry slope, coast | `0683` curled grass, `0687` rosettes with runners, `0694` purple globes | `1181` tussock, `1183` ring grass, `1187` succulent carpet, `1190` lichen boulder, `1194` heather |
| Meadow, path edge | `0691` flat dock, `0692` red bells, `0693` daisies, `0695` thorn canes, `0698` coin leaves | `1191` dock thicket, `1192` red bush, `1193` cream umbels, `1195` thorn thicket, `1200` full meadow |

Good order for planting a slope: big pieces first (`1195`, `1184`, `1181`), then Batch_007, then the thin young pieces of this set at the outer edge so that no patch ends in a hard line.
