# Batch_056 - Lighting and street furniture: sheltered, rain-exposed and repaired versions

Catalog rows **ORRA-1761 to 1780** (variant V4, sheltered plaza arrangement), **ORRA-2261 to 2280** (V5, rain-exposed weathered arrangement) and **ORRA-2761 to 2780** (V6, repaired historic
street installation): 60 assets and 2 companion pieces, 62 meshes. They continue the street set `ORRA-0261` to `0280` (Batch_009) and its lane and square versions (Batch_026).

None is a recoloured copy. The three groups answer three different questions:
* **V4, dry places** (arcades, halls, glass roofs): fine glass, tiles, dyed yarn, painted panels, lamps without a stone foot, things that would not survive a storm.
* **V5, open places** (quay, headland, open road): stone, slate, copper hoods, drip lips, drain slots, louvres. Paint has lifted, timber is grey, moss sits on the wet sides.
* **V6, old pieces kept in use:** sleeves, cramps set in lead, iron shoes, splints, wire staples, new boards and tiles beside old ones. Every repair answers a break that can be seen.

The set follows the project owner's concept pictures: green cast iron with glass, copper roofs and gutters, pale stone with moss, yellow and blue striped cloth, brass taps.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the ground, z = 0. The front looks to -Y in Blender (Unreal: +Y).
* **Against a wall:** back at y = 0. `1768` settle and `1773` half tub stand on the ground; the others need a fixing height:

| Piece | Height of the pivot |
|---|---|
| `1766` tile shield, `2766` old shield | 1.55 m |
| `2266` quarter hood | 1.6 m |
| `2264` goose neck | 2.7 m or higher |

* **Under a ceiling or a hook:** `1763`, `1764`, `2263`, `2763`, `2764`. They hang below the pivot; leave 2.2 m clear under the lowest point where people walk.
* **On a table or a sill:** `1765`, `1767`, `2265`, `2267`, `2765`, `2767`: centre of the base.
* **Lines:** `1777` and `2777` start at the foot of the first post and run along +X; `2277` is a triangle round its middle.

## Pieces that go together
* **Bells:** put `StormBell_Bell` on the `bell` point of `StormBell_LouvreTurret`, and `OldPier_Bell` on the `bell` point of `OldPier_IronBellFrame`. Both swing round local X.
* **Benches 2269:** the S-shaped bench has the points `end a` and `end b`; several in a row make a wave along a sea front.
* **Bench 2769** has the arc of the other round benches of the set: the centre is 2.03 m in front of the pivot.
* **Rain:** `2270` has a `drain`, `2273` and `2278` a `spill` point. That is where a water effect or a gutter piece of Batch_054 can start. `2272` needs a pipe at `water_in`.

## Light
Flames are emissive (`M_BM_LampGlow`), and every lamp has one or more `light` points in the manifest (`snap.connections`) for a warm point light. The milk glass of `1764`, `2764` and others
(`M_BM_OpalGlass`) glows weakly by itself (emissive about 1.1), so that it does not look dead by day. Flames do not flicker by themselves.

## Sizes
| Row | Sheltered (V4) | Rain-exposed (V5) | Repaired (V6) |
|---|---|---|---|
| 61 Street lamp | two baskets on three feet, 2.56 m | four legs, copper hat, 3.5 m | sleeved old post, new crook, 3.45 m |
| 62 Low light | iron lattice, 0.89 m | stone rings, 0.93 m | cracked stone, new brass head, 0.98 m |
| 63 Hanging lantern | three on an oak bar | under a copper bell | tin and amber panes, on a rope |
| 64 Glass lamp | milk-glass bowl on chains | goose neck with glazed hat | leaded panes, no two alike |
| 65 Oil lamp | pleated linen shade | heavy foot, guard wires | new tin tank, wired glass |
| 66 Wall light | tiled shield, two glasses | quarter-round copper hood | riveted copper, new arm |
| 67 Candle | mirror between turned posts | small clay house | saucer held with staples |
| 68 Bench | settle with panels, 2.42 m | split log on stones, 2.07 m | one iron end, one oak end, 1.86 m |
| 69 Round bench | half ring with a back, 4.45 m | S of stone slabs, 5.8 m | cramped slabs, brick leg, 3.05 m |
| 70 Shelter | glass roof, both sides, 3.9 x 2.5 m | stone hut, 3.0 x 1.7 m | old frame, new feet and tiles, 3.5 x 1.8 m |
| 71 Table | round, four curved benches | slate on stone feet | new boards on old trestles |
| 72 Drinking water | glazed urn, two taps | hutch with its own gutter | old hand pump, split bowl |
| 73 Planter | half tub with tiles, ferns | rain garden with a spout | trough with an oak end |
| 74 Tall pot | footed urn, hanging ivy | three salt-glazed rings | jar with staples and a band |
| 75 Notices | folding screen | glazed case, stone posts | old board in iron shoes |
| 76 Signs | ring with six tablets | stone pillar, copper arrows | splinted post, four odd arms |
| 77 Washing | winch line, 3.8 m | triangle of driftwood posts | spliced ropes, new foot, 4.2 m |
| 78 Shade | cloth that slides on wires | copper funnel on one column | patched sail on four masts |
| 79 Drying | dyed yarn | kelp on crossed poles | herbs on an old cart wheel |
| 80 Clock and bell | two dials on a column | storm bell in a louvred shaft | bell on the stump of a gate pier |

