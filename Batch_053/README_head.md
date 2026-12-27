# Batch_053 - Understory: wet-shade, wind-swept and dormant forms

Catalog rows **ORRA-1681 to ORRA-1700** (variant V4, wet shaded growth), **ORRA-2181 to ORRA-2200** (V5, sunward and wind-exposed) and **ORRA-2681 to ORRA-2700** (V6, dormant or naturally wilted):
60 plants and ground covers. They complete the ground-cover family: the normal forms are in Batch_007 (`0181` to `0200`), the young and the old ones in Batch_031 (`0681` to `0700`, `1181` to `1200`).

Every piece has its own build. The same grass hangs over a dripping ledge, streams away behind a stone, or lies on the ground as a straw star; none of them is a scaled or recoloured copy of another.
All leaves use the shared atlas of Batch_007, so the sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
* **One wind for the whole map.** In all windy pieces (`2181` to `2200`) local +X points downwind, which on this coast is also towards the fixed sun. Keep them parallel, with about 15 degrees of freedom. Wrongly turned pieces are
  easy to see. Exception: `2197` hangs on a rail; its shoots stream to local -Y (Unreal: +Y).
* **Light from one side.** `1683`, `1692`, `1693`, `1694` lean or flower towards +X, `2184` stands edge-on to it, `2187`, `2192`, `2193` are red or in flower on that side.
* **Edges.** `1681`, `1687`, `1689` belong on the front edge of a wet ledge, `1685` and `1696` under an overhang, `2196` on a wall top. For these z = 0 is the edge and the plant hangs down on the -Y side (Unreal: +Y).
  `2696` stands against a wall with its face at y = 0.
* **Rails.** `1697`, `2197` and `2697` are 2 m modules for a round rail of up to 6 cm at 0.95 m height. The rail is not included.
* **Water.** `1682`, `1686`, `1691`, `2186` and `2686` have z = 0 at the water or mud line. `1700` needs a water plane at about z = 0.02.
* **Wind in the material** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The material recipe is in `UNREAL_IMPORT.md`.
* **Collision** only where a body would really be stopped: the stones of `1683`, `1688`, `2181` and `2190`, the shrubs `1695`, `2195`, `2695`, the sheaves of `2686`. `2183` has one round hull and may roll.

## Where they belong
| Place | Wet shade (V4) | Sun and wind (V5) | At rest (V6) |
|---|---|---|---|
| Ledges, walls, rails | `1681`, `1685`, `1687`, `1689`, `1696`, `1697` | `2185`, `2187`, `2196`, `2197` | `2687`, `2696`, `2697` |
| Rock and stone | `1688` creeper on a stone, `1690` leafy lichen | `2189` cracked moss, `2190` bird stone | `2689` rolled-back moss, `2690` ghost rings |
| Shade, ravine, wood | `1684`, `1692`, `1693`, `1694`, `1695`, `1699` | | `2684`, `2685`, `2698`, `2699` |
| Water and bank | `1682`, `1686`, `1691`, `1700` | `2182`, `2186`, `2199` | `2682`, `2686` |
| Open slope, cliff top | `1683` | `2181`, `2183`, `2184`, `2188`, `2191` to `2195`, `2200` | `2681`, `2683`, `2688`, `2691` to `2695`, `2700` |
| Paving, gutters | `1698` leaf dam | `2198` leaf ripples | |

The dormant forms are meant as a minority: one in five to one in ten between living plants. A whole slope of them tells the player that something is wrong with the water.
