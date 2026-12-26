# Batch_028 - Kitchen, bakery and dining: cottage and bakery versions

Catalog rows **ORRA-0781 to ORRA-0800** (variant V2, compact cottage form) and **ORRA-1281 to ORRA-1300** (variant V3, larger bakery or communal form): 40 assets and one companion piece.
They are the small and the large sister of the kitchen set `ORRA-0281` to `0300` (Batch_010).

None is a scaled copy. The cottage pieces save space: they hang on the wall, fold, or stand in a corner. The large ones are worked by several people at once: two oven mouths, a hearth for a hall,
a bench with dough troughs, a rack on the ceiling, a table for sixteen to eighteen. The set follows the project owner's kitchen picture (stove with arched door and copper flue, green cupboard
with brass cup pulls, bracket shelves with jars, jug and trailing plant, cut bread on a board) and the wash trough with copper pipe, red hand wheel and brass taps from the street picture.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor:** z = 0 is the floor. Pieces for a wall have their back at y = 0 and open to -Y (Unreal: +Y).
* **Free-standing pieces with a back** (`0781`, `0784`, `1281`) have the pivot in the middle; the distance to the wall is in the asset table.
* **Table pieces** stand on z = 0, their own underside.
* **Hanging pieces:** fixing heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0789` peg rail with shelf | 1.65 m |
| `0797` food safe | 1.0 m |
| `0798` two bracket shelves | 1.35 m |
| `1289` ceiling rack | ceiling height; its lowest point hangs 1.55 m below |
| `1298` spice wall | 0.8 m |

## Pieces that go together
* **Small bread oven `0782`:** the mouth stands on the inner face of the kitchen wall, the bulge on the outer face at the same x. No hole in the wall is needed.
* **Bench and board:** the long kneading board `1286` lies on the bench `1284` with its lip over the front edge; the carry board `1288` lies across it.
* **Cauldron and paddle:** `1295` fits the cauldron `1290`.
* **Rack over island:** `1289` over `1285`, ceiling 3.0 m or higher.
* **Pantry wall `1297`:** the sides are plain, so two stand side by side. Module 2.77 m over the top moulding.

## Light
The fires (`M_BM_LampGlow`) are emissive. `fire` points in the manifest (`snap.connections`) are places for one warm point light each: `0781`, `0783`, `1281`, `1282`, `1283`, `1290`.

## Sizes
| Row | Cottage (V2) | Bakery and hall (V3) |
|---|---|---|
| 81 Stove | corner stove, arched glazed door, 0.60 m | range with six plates, boiler and copper hood, 2.72 m |
| 82 Bread oven | bulge outside, mouth inside | roofed stone oven with two mouths, 4.0 x 2.9 m |
| 83 Hearth | tiled arch with fire basket, 1.02 m | hall fireplace with ceramic columns, 3.0 m |
| 84 Counter | green cupboard with kneading slide | bench with two dough troughs and rack, 3.2 m |
| 85 Stone counter | slab on wall brackets, 1.1 m | free island on four piers, 2.8 m |
| 86 Kneading board | round, 46 cm | for three bakers, 1.8 m |
| 87 Rolling pin | tapered, no grips, 43 cm | roller on a cradle, 1.03 m |
| 88 Bread | half a loaf, slice, three rolls | sixteen loaves on a carry board, 2.3 m |
| 89 Pan rack | peg rail with shelf, 0.82 m | oval rack on ceiling chains, 1.56 m |
| 90 Cooking pot | 1.5 litres with bail and trivet | 100 litres on an iron stand, with tap |
| 91 Kettle | two cups, side grip | tea urn, 20 litres, two taps |
| 92 Mortar | hand size, 12 cm | on the floor, pestle guided by a post, 2.0 m |
| 93 Mixing bowl | batter bowl with handle, 22 cm | dough basin with lugs, 59 cm |
| 94 Dish | small fluted dish, 21 cm | oval platter with grips, 67 cm |
| 95 Spoon | tasting spoon with hook, 22 cm | stirring paddle, 1.34 m |
| 96 Cutting board | herb board with rocker knife | bread station with crumb grid and saw |
| 97 Pantry | food safe on the wall | wall of three bays, 2.7 x 2.36 m |
| 98 Spices | two bracket shelves | 24 drawers and about 60 jars, 1.8 m |
| 99 Table | gate-leg table, one leaf up | hall table, 4.8 m |
| 00 Basin | copper bowl in a wall shelf | stone trough with two basins, 2.4 m |
