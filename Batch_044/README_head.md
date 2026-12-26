# Batch_044 - Modular town architecture: quayside, hillside and repaired

Catalog rows **ORRA-1501 to ORRA-1520** (variant V4, quayside), **ORRA-2001 to ORRA-2020** (variant V5, hillside) and **ORRA-2501 to ORRA-2520** (variant V6, repaired legacy),
all `P2_Map_Variation`: 60 assets. Row 2016 is a stepped apartment wing in three pieces (lower end, middle, upper end), so there are 62 meshes. They are sisters of
`ORRA-0001` to `0020` (Batch_005) and of the narrow and wide versions in Batch_019.

Each piece has its own plan, openings and roof; none is a scaled or repainted copy. What they share on purpose: materials, windows, shutters, hoods, gutters and chimneys, so that the town stays one town.

| Version | What it is for | How you recognise it |
|---|---|---|
| V4 quayside | next to salt water | floor 0.9 to 1.35 m above the paving on a dressed plinth, a slate damp course, a boarded porch or canopy at the door, mooring rings, fenders, flood boards |
| V5 hillside | plots with a height difference | footings that step with the ground, doors on two levels, retaining walls whose ends are connection points |
| V6 repaired | the oldest streets | walled-up openings, new stones, brick patches, new timbers beside old ones, tie plates, filled cracks, shores, copper sheet on the roof |

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Same grid as Batch_005 and 019: wall panels and foundations are **4 m** long, storeys **3.0 m**. Walls start at x = 0 and run along +X. The street face is y = 0 and looks to -Y (Unreal: +Y).
  z = 0 is the **floor**, not the street.
* **Quayside walls 1501 to 1503 bring their own plinth** down to z = -1.2 or lower; the paving belongs at z = -0.90. **1504** is a tall foundation instead: it goes under the ordinary panels 0001 to 0003, with the quay at z = -2.20.
* **Hillside walls 2001 to 2003** carry a deep base and a retaining wall. The ground line each one is made for is in its note in the table below. **2004** goes under ordinary panels: ground at -0.55 at its start, -2.25 at its end.
* **Repaired walls 2501 to 2503** have a low base and stand on a street at z = -0.15; **2504** goes under them or under 0001 to 0003.
* **Round corners 1505, 2005, 2505** have the size of ORRA-0005 (2 x 2 m). The outgoing wall starts at (2, 2) and is turned +90 degrees in Blender, **-90 degrees of yaw in Unreal**.
* **Street corners 1506, 2006, 2506** are facades: open at the back, no roof, corner door open.
* **Arcade bays 1517, 2017, 2517** are 4 m long, 3 m deep and 4 m high like ORRA-0017. **2017 climbs**: the next bay stands 4 m further and 0.64 m higher.
* **2016** stands on a street that rises 0.95 m per house: middle piece at x + 5.4 m, z + 0.95 m, upper piece at x + 10.8 m, z + 1.90 m. The middle piece can be repeated.
* **1507, 2007, 2507** are one-storey ground floors, as in their catalog row. They repeat every 4.5 m or 4 m, need the wall ring and roof from Batch_020 and must not be stacked.
* **Stair towers 1519, 2019, 2519** stand with the blind west side against a building; it needs openings at z = 3.0 and z = 6.0 (2019: 3.1 and 6.2, the floor heights of the merchant house 2009).
* All connection points, also the free ends of the retaining walls, are in `manifest.json` under `snap.connections`, in metres, with the direction pointing out of the piece.

## Sizes of the buildings
Walls: rubble, plaster and brick 0.30 m, timber frame 0.20 m, boards 0.16 m. "Ground" is the ground height in front and behind, measured from the ground floor.

| Piece | Plan (m) | Walls, bottom to top | Storeys (m) | Roof | Ground front / back (m) |
|---|---|---|---|---|---|
| 1507 / 2007 / 2507 | 4.5 x 8 / 4 x 8 / 4 x 8 | plaster / rubble / plaster | 3.0 | none | -0.90 / -1.05 to -0.15 / -0.15 |
| 1508 | 7.4 x 5.6 + 2.8 x 4 | rubble, plaster; boards | 2 x 3.0; 2.6 | gable 40 deg slate, lean-to shingle | -1.05 / -0.90 |
| 2008 | 6.4 x 5.8 | rubble, boards | 2 x 2.9 | gable 44 deg shingle | -0.15 / +2.75 |
| 2508 | 6.2 x 5.6 + 2.4 x 3.6 | rubble, boards; brick | 2 x 2.9; 2.5 | gable 42 deg slate, lean-to clay | -0.15 |
| 1509 | 9 x 9 | rubble, plaster, plaster | 3 x 3.0 | hip 30 deg clay, lookout | -1.20 / -1.05 |
| 2009 | 8.4 x 9 | rubble, plaster, plaster | 3 x 3.1 | gable 40 deg clay | -0.15 / +2.95 |
| 2509 | 8.6 x 9 | rubble, plaster, frame | 3 x 3.1 | hip 36 deg clay | -0.15 |
| 1510 | 7.8 x 5 + 2.3 x 3.2 | plaster; rubble | 2.8; 2.5 | gable 42 deg slate, lean-to | -1.25 / -1.10 |
| 2010 | 8.4 x 5 + 3 x 5 | rubble | 2.8; 3.6 | gables 44 deg clay | -0.45 / -0.35, falls 1.35 along the front |
| 2510 | 4.4 x 5 + 3.6 x 5 | rubble; brick | 2.8 | gable 44 deg, half clay, half slate | -0.95 / +0.35 |
| 1511 | 6 x 8.4 + porch 3 x 2.4 + chancel 3 x 1.9 | rubble | 4.0; 2.9; 3.0 | gables 50 / 46 deg slate | -1.05 / -0.90 |
| 2011 | 5.6 x 8.6 + aisle 2.2 x 5 | rubble | 3.8; 2.7 | gable 54 deg clay, lean-to | -1.95 / +0.15 |
| 2511 | 6 x 9 | rubble | 4.0 | gable 50 deg slate | -0.33 / -0.15 |
| 1512 | 14 x 9 | rubble, plaster | 2 x 3.8 | hip 28 deg copper, turret | -1.35 / -1.20 |
| 2012 | 13 x 10 + stair 3.4 x 4 | rubble, plaster | 2 x 3.8 | hips 32 / 44 deg slate | -0.15 / +3.55 |
| 2512 | 12 x 9 | rubble, plaster | 2 x 3.8 | hip 30 deg clay | -0.15 |
| 1513 | 11 x 13 + 2.6 x 3.6 | brick; boards | 2 x 3.6; 2.7 | gable 31 deg slate, lean-to copper | -1.10 / -1.00 |
| 2013 | 9 x 12 | rubble, brick | 2 x 3.6 | gable 36 deg clay | -0.15 / +3.45 |
| 2513 | 10 x 13 | brick | 2 x 3.6 | gable 33 deg slate | -0.15 |
| 1514 / 2014 / 2514 | 5.4 x 7 / 4.8 x 7.2 / 5 x 7 | boards | 2.6 / 2.6 / 2.5 | hip 46 deg / gable 48 deg / gable 50 deg, shingle | -1.35 / -2.35 to -0.55 / -0.95 |
| 1515 | 8 x 5.6 + 2.8 x 3.6 | boards | 2.7; 2.5 | gable 30 deg slate, lean-to copper | -3.00 / -0.75 |
| 2015 | 7 x 5.6 | boards | 2.7 | gable 30 deg shingle | -3.30 / -0.45 |
| 2515 | 6.6 x 5 + 2.2 x 3.4 | boards | 2.7; 2.45 | gable 28 deg copper, lean-to shingle | -2.70 |
| 1516 | 13 x 6.2 | rubble, plaster, plaster | 3 x 2.9 | hip 32 deg clay | -0.95 |
| 2016 | 3 x (5.4 x 6.4) | rubble, plaster, plaster | 3, 3 and 2 x 2.9 | gable 30 deg clay | -1.15 / -1.00, rises 0.95 along the front |
| 2516 | 12.4 x 6 | rubble, plaster, plaster | 3 x 2.9 | gable 30 deg clay | -0.15 |
| 1519 / 2019 / 2519 | 3.7 x 3.7 / 3.6 x 3.6 / 3.5 x 3.5 | rubble / rubble, frame / rubble, brick | 3 x 3.0 / 3 x 3.1 / 3 x 3.0 | hip copper / gable clay / lean-to slate | -0.90 / -0.15 to +3.72 / -0.15 |
| 1520 / 2020 / 2520 | 12 x 12 / 10 x 14 / 12 x 14 | open, posts on stone feet | eaves 3.6 | 34 deg slate / 32 deg slate / 32 deg clay, all with a lantern | -0.90 / -1.60 to -0.15 / -0.15 |

## Enterable or closed
| Enterable | Walk-through, no rooms | Closed or facade only |
|---|---|---|
| rows 07 to 11, 13 to 16 and 19 of all three versions | 1517, 1518, 1520, 2017, 2018, 2020, 2518, 2520; 2517 through its door into the walk behind | wall panels, foundations, round corners; street corners 1506, 2006, 2506 (open back); council halls 1512, 2012, 2512 (only the arcade is open) |

Open doors are modelled open and fixed; they are not separate meshes. Rooms are bare: floors, stairs, partitions and roof timbers, no furniture and no lights. Attics are closed.

## Light and weather
Same rule as in Batch_005: the low sun comes from the front right (-Y and +X in Blender). Louvred shutters, hoods and porches are on those sides, moss and damp on the others.
**Do not turn a building by 180 degrees.** Wetness, moss and grime are vertex colours (R, G, B).

## Materials
All materials exist in earlier batches (mostly Batch_005, 008 and 019); reuse the instances if you already have them. New timber, new lime, new plaster and new brick in the repaired pieces are the clean instances of the same materials.
Painted timber (`M_BM_PaintedTimber_*`): ORM blue is a paint mask, Metallic 0. Tinted plaster and dark copper: tint everywhere. Glass (`M_BM_Glass*`): opaque, dark, glossy.
