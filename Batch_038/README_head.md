# Batch_038 - Markets and food: household and communal versions

Catalog rows **ORRA-0861 to ORRA-0880** (variant V2, small household vendor) and **ORRA-1361 to ORRA-1380** (variant V3, large communal market): 40 assets and seven companion pieces (parts that move). They are the
small and the large sister of the set `ORRA-0361` to `0380` (Batch_013).

None is a scaled copy. The small pieces belong to people who sell from a doorstep, out of a back basket or from a folding stand: they can be carried, folded or hung on a house wall. The large ones belong to a market
that is there every day: they are open to two sides, stand on skids and green iron frames, and hold stock for many buyers. Striped and cream cloth, dark green iron, copper and pale stone follow the project owner's
concept pictures.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the ground:** z = 0 is the ground, the buyers stand on the -Y side (Unreal: +Y). The pivot is the middle of the footprint. The market pieces have no foundation: on a slope they need a level spot.
* **On a table or a cart bed:** `0863`, `0864`, `0875`, `0876` and `0877` stand on z = 0 as on a table top.
* **On the wall:** the back of `0871` is the plane y = 0; hang it at 1.50 m, the fish reach 0.44 m below the pivot.
* **From above:** `0870` hangs from a hook at the pivot and reaches 0.89 m down. `1370` hangs from the ceiling at z = 0 and reaches 1.22 m down; a room of 3.35 m leaves 2.13 m under the herbs.
* **On a vehicle:** the pivot of the rain hood `0880` lies between the rails of the hand truck `ORRA-0901`, at (-0.0195, 0, 0.98) m of the truck. The pivot of the canopy `1380` is the middle of the bed of the long dray `ORRA-1401`, 0.86 m above
  the ground.

## Moving parts
Each is a separate mesh with the pivot on its axis. The place on the fixed part is in `manifest.json` under `snap.connections`. The angles and ways below were run through with the finished files; nothing cuts into the fixed part. The draw rod of the scale just touches its guide ring at the end of the swing.

| Part | Belongs to | Movement (Blender axes) |
|---|---|---|
| `0863` Beam with pan and weight | Steelyard_Stand, point `beam_pivot` | swings round Y, 8 degrees either way |
| `0872` Star with six loops of dried fruit | StringStar_Stand, point `star_pivot` | turns round Z without end |
| `0875` Bell of glass | CheeseStand_Turned, point `bell_seat` | lifts straight up |
| `0876` Lid | BeltTill_Box, point `lid_slide` | slides 0.23 m to +X |
| `1363` Arm of the scale | PlatformScale_Body, point `arm_pivot` | swings round Y, 1.5 degrees either way |
| `1369` Jar, used three times | OilCradles_Stand, points `jar_1` to `jar_3` | tips round X from 0 to 75 degrees, the neck comes down to the front |
| `1376` Drawer | CashDesk_Grille, point `drawer` | slides 0.30 m to +Y, to the seller |

## Clear heights
Lowest point over the place where buyers stand, measured in the finished files: umbrella `0878` 2.10 m, lamps of the price board `1377` 2.11 m, roof of the stall `1378` 2.40 m at its edge and 2.30 m at the front of the table. Under the wing of the canopy `1380`,
set on the dray, it is 2.15 m; its two stays come down to 2.07 m close to the wheels. The lamps of `1361` hang at 1.98 m, but over the goods, not over the walkway.

## Pieces that go together
* **Table of a small seller:** `0863`, `0875`, `0876` and `0877` were made for one table of 1.6 m or more.
* **Fish side:** `1362` herring baskets, `1371` press stack and `1363` platform scale. A herring basket is 0.51 m wide, the plate of the scale 0.60 m.
* **After hours:** `0879` and `1379` are closed, `0880` covers the truck. Use them for the night state of a market.
* **Cart stall:** `ORRA-1401` with `1380`; small pieces such as `0861` and `0864` stand on its bed.

## Sizes
| Row | Household (V2) | Communal (V3) |
|---|---|---|
| 61 Produce crates | two boxes on a doorstep, 0.62 m | stepped terrace open to two sides, 2.44 m |
| 62 Fish baskets | two pot-bellied creels | seven herring baskets on a skid, 1.60 m |
| 63 Market scales | steelyard with a pan for the table | platform scale, 1.28 m high |
| 64 Fruit basket | trug of split boards, 0.54 m | rack of green iron with tilted baskets, 2.14 m |
| 65 Root basket | back pannier, 0.91 m high | hamper on a push trolley, 1.41 m |
| 66 Pottery | pots on a cloth on the ground, 1.21 m | stand for both sides, 2.32 m |
| 67 Cloth | pedlar's pack frame, 1.06 m high | gantry with hanging cloths and bolts, 2.80 m |
| 68 Grain sacks | bench with small sacks, 1.07 m | stack of fourteen sacks with five open ones, 1.87 m |
| 69 Oil jars | carrier for four jars | three big jars that tip in cradles, 2.26 m |
| 70 Herbs | hoop with nine bundles | grid under the ceiling, 2.11 m |
| 71 Dried fish | peg board for the wall, 0.86 m | press stack with bundles, 2.24 m |
| 72 Dried fruit | star with six loops | garlands on two rails over four trays, 2.46 m |
| 73 Flour | keg on a stool | cask on a frame with slide gate and sack, 1.92 m high |
| 74 Bread | tray on a folding stand, 0.64 m | cart with three steps, 2.28 m |
| 75 Cheese | turned stand with a glass bell | wall of wheels with a cutting table, 2.10 m |
| 76 Money box | belt till, 0.42 m with its strap | pay desk with a brass grille, 1.25 m |
| 77 Price board | block with five placards | twelve slates under a copper roof with lamps, 2.46 m |
| 78 Produce stall | sloping tray under an umbrella | butterfly stall over a long table, 4.11 m |
| 79 Closed stall | covered trestle table, 1.80 m | double stall with laced walls, 5.32 m |
| 80 Cart canopy | rain hood for a hand truck, 0.54 m | canopy with a folding wing, 2.71 m |
