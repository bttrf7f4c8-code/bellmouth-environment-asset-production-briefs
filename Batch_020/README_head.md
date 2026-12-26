# Batch_020 - Roofs, rainwater, balconies, galleries and stairs, narrow and wide

Catalog rows **ORRA-0521 to ORRA-0540** (variant V2, narrow bay and tighter supports, `P1_Map_Core`) and **ORRA-1021 to ORRA-1040** (variant V3, wide span and larger support
spacing, `P2_Map_Variation`): 40 assets and 27 companion pieces (gable ends, end caps, corners, leaves), 67 meshes. They are the narrow and wide sisters of `ORRA-0021` to `0040` (Batch_008).

Every one has its own structure: other spans, other timber, another way of carrying the load. None is a scaled copy of the first version.

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Same axes as Batch_008. Roofs: x runs along the eave, y = 0 is the front wall face, y grows inwards, **z = 0 is the wall head**. Balconies, galleries and stairs: wall face at
  y = 0, street side -Y (Unreal: +Y), z = 0 is the finished floor, the street lies at z = -0.15.
* **The storey above ORRA-0507 and ORRA-1007** (Batch_019) is here. Put the wall ring on the house at z = 3.0, then the roof on the ring:
  * 0507: `KneeWall3x9` at (0, 0, 3.0); `SteepBay` four times at (3, 2.375 n, 4.5), turned +90 degrees (**Unreal yaw -90**); `SteepGable` at (3, 0, 4.5) with +90 and at (0, 9.5, 4.5) with
    -90 degrees. The ridge runs away from the street. Or use the roof terrace `TerraceHood` at (0, 0, 3.0) instead of ring and roof.
  * 1007: `KneeWall7x8` at (0, 0, 3.0); `ShedDormer7m` at (0, 0, 4.1); `ORRA-0021 GableEnd` (Batch_008) at (0, 0, 4.1) and turned by 180 degrees at (7, 8, 4.1). Or the terrace
    `TerracePergola` at (0, 0, 3.0).
* **Repeating bays** join end to end along +X: 0521 (2.375 m), 0522 (2 m), 0524 (2.5), 0526 (2), 0537 (2.5), 1021 (7), 1022 (6), 1023 mid (5), 1024 (6), 1026 (5), 1037 (5). Each needs its end piece.
  End pieces marked "mirrored" in the notes need scale X = -1 on the other side, not a turn.
* **Slopes.** The steep parts 0527, 0533, 0534 fit only the 52 degree roof 0521. The parts 1027, 1033, 1034 fit every 38 degree roof (0021, 0031 and 1021). Their lead aprons are shaped for that slope.
* **Gutters.** All gutters use the axis of ORRA-0028, 68 mm in front of the fascia, so a roof keeps its connection points. The three sections differ: do not mix them in one run.
* Connection points are in `manifest.json` under `snap.connections`, in metres, with the direction pointing out of the piece.

## Sizes
| Row | Narrow (V2) | Wide (V3) |
|---|---|---|
| 21 Clay gable roof | 3 m span, 52 deg, flat tiles, rafter pairs every 0.40 m with collars, no purlins; stepped gable with hoist beam; wall ring 1.5 m | 8 m span, 7 m bay, 38 deg, long shed dormer with four windows; wall ring 1.1 m |
| 22 Standing seam roof | bent copper canopy 2 m on two iron brackets | 5 m lean-to, 6 m bay without a post, two glued beams, rooflight |
| 23 Shallow hip roof | pavilion roof 4 x 4 m, slates, four hips on one post-free frame | 10 m deep hall, hipped end with a small vent gable, 5 m middle bay |
| 24 Sawtooth roof | 2.5 m tooth, 6 m across, clay tiles, posts every 0.74 m | 6 m tooth, 12 m across, timber and iron girder behind the glass, sheet metal |
| 25 Flat parapet roof | terrace 3 x 9.5 m, boarded stair hood with a copper roof, pierced clay parapet | terrace 7 x 8 m, iron rails between piers, pergola on four posts |
| 26 Curved slate roof | pointed bow, 4 m span, 3.1 m high, ribs every 0.40 m; brick gable | low bow, 10 m span, laminated arches 2.5 m apart with iron ties, lead crown; gable with fan window |
| 27 Ridge | short tiles with combs for 52 deg; end with spike | raised ventilating ridge for 38 deg; boarded end |
| 28 / 29 Gutter, corners | hollowed timber trough, straps every 0.40 m; outlet, stop, two corners | lead-lined box 0.27 m wide on consoles 1.5 m apart; outlet, stop, two corners |
| 30 Downspout | square lead pipe 58 mm, clips every 0.7 m, throat stone; neck, 3 m pipe | cast pipe 160 x 115 mm, collars every 1.5 m, boot and grate; hopper, 3 m pipe |
| 31 Truss | king post, 5 m, one every 1.2 to 1.5 m | trussed rafters with iron rods, 12 m, one every 4 to 6 m |
| 32 Roof lantern | six-sided, 0.92 m, glass roof, spike | monitor 2.4 x 4.4 m, solid roof, louvred ridge |
| 33 Chimney | one flue, 0.47 m square, brick, for 52 deg | six flues, 0.58 x 2.48 m, plaster with stone corners, for 38 deg |
| 34 Roof vent | round neck with a turning bent hood, for 52 deg | louvred vent 2.6 m long, for 38 deg |
| 35 Timber balcony | 1.6 x 0.75 m, five double joists, sawn boards | 5 x 1.5 m on three long struts, crossed panels |
| 36 Stone balcony | half oval 1.64 x 0.86 m on one stacked corbel, iron rail | 4.2 x 1.25 m, four scrolled consoles, turned balusters |
| 37 Gallery | 1.4 m deep, turned posts every 1.25 m, sawn arches, sheet metal, clay floor | 3 m deep, one heavy post every 5 m, clay tiles, stone floor |
| 38 Gallery screen | two folding leaves with woven laths for 1.25 m | two fixed lattices and a sliding leaf for 5 m |
| 39 Timber stair | winding, 2.5 x 2.6 m, 18 risers of 0.175 | two flights along the wall to one platform, 13 m of wall |
| 40 Stone stair | treads that grow out of the wall, 6.1 m of wall | 3 m wide, straight out, half landing, side walls with recesses |

All stairs and balconies are made for an upper floor 3.0 m above the ground floor, 3.15 m above the street.
