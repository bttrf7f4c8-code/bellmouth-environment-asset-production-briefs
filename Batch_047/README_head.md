# Batch_047 - Doors and windows for courtyards, for the coast and with old repairs

60 catalog rows, each with its own construction:

* **ORRA-1541 to 1560**, V4 "sheltered courtyard": tiled reveals, open slats, trellis, herbs and climbing iron leaves. Built for walls the wind does not reach.
* **ORRA-2041 to 2060**, V5 "coast-facing": bleached timber, tarred seals, copper sheathing, storm boards, lead and copper hoods, flood boards.
* **ORRA-2541 to 2560**, V6 "repaired legacy": old frames that were kept in use. Every repair has a cause that can be seen: a rotten foot, a lost lock, a moved floor, a broken pane.

The V1 pieces of the same twenty subjects are in Batch_008 (0041 to 0060), V2 and V3 in Batch_022 (0541 to 0560, 1041 to 1060). No piece here is one of those at another size; the table "What is different"
says what was changed for every row. Leaves, sashes, shutters, flaps, boards, bars and props are separate companion meshes with the pivot on their hinge or slide line.

Staging only. Nothing here touches the live Orra project.

## Look

Taken from the concept pictures: pale plaster and limestone, dark green and slate blue joinery, dark green iron, brass handles, copper that has gone green in streaks, cream and dark green tiles, wisteria round
a door. V6 mixes the paints of several houses on purpose (blue, green, red, bare new wood).

New materials in this batch: `M_BM_CopperSheetSea` (copper sheet in sea air), the bleached timber and the glazed tiles; see the material table. All others are the ones of Batches 008, 021 and 022. The same
material name always means the same texture.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). x runs along the wall, y = 0 is the outer wall face, the wall body lies behind it (y > 0). Walls are 0.30 m thick.
* **Doors:** z = 0 is the finished floor, x = 0 the middle of the opening. Most streets lie at z = -0.15 m. **Windows:** z = 0 is the sill of the opening, x = 0 its middle. **Hatches and bench:** z = 0 is
  the paving. **Fittings:** see the pivot column.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* The point where a moving part belongs is in `manifest.json` under `snap.connections` of the fixed part.
* All moving parts are modelled closed. The previews show some of them open.
* "Bare opening" means the plain hole in the wall, without a stone or brick surround: the piece brings its own casing or tiles and covers the edge.

## Openings

| Row | Opening, width x height | Remarks |
|---|---|---|
| 1541 CourtDoor | bare, 1.16 x 2.24 m | two half leaves above each other |
| 1542 SlattedYardDoor | bare, 2.04 x 2.64 m | |
| 1543 TiledArchDoor | bare, 1.24 x 2.44 m, arch, rise 0.34 m | |
| 1544 BenchHatch | hole of 1.30 x 0.70 m in the paving, against a wall | 1.35 m of plain wall behind it |
| 1545 GlazedSlidingDoor | bare, 2.20 x 2.50 m | leaves slide inside the opening |
| 1546 NichePortal | wall gap of 1.96 x 2.58 m | leaves 1.16 x 2.24 m for ORRA-0041, 1541 or 2541 on the `door` point |
| 1547 TrellisFrame | around a bare opening of 1.16 x 2.24 m | needs 1.26 m of wall on both sides of the middle |
| 1548 ServingWindow | bare, 0.94 x 0.86 m, sill 1.10 m | counter reaches 0.45 m into the yard |
| 1549 FoldingShopWindow | bare, 2.44 x 2.70 m, down to the floor | |
| 1550 LatticeClerestory | bare, 0.66 x 2.24 m | |
| 1551 PetalWindow | round, 0.86 m | |
| 1552 BranchLeadedWindow | bare, 1.14 x 1.74 m, arch, rise 0.36 m | |
| 1553 InwardCasement | bare, 1.04 x 1.34 m | leaves open into the room |
| 1554 ArchedLouverPair | arched window of 1.04 x 1.44 m, rise 0.26 m | |
| 1555 PiercedShutter | 0.94 x 1.24 m | |
| 1556 PushOutLouver | bare, 0.94 x 1.24 m | |
| 1557 TileTroughLedge | under windows from 0.9 m width | |
| 1558 RoofLantern | flat roof, hole of 1.10 x 1.10 m | |
| 1559 ClimberGrille | in front of up to 1.10 x 1.40 m | |
| 1560 FretTransom | bare, 1.16 x 0.44 m | over doors of 1.16 m |
| 2041 StormDoor | bare, 1.20 x 2.26 m | |
| 2042 SeaGateDoors | bare, 2.30 x 2.80 m | flood boards up to 0.90 m |
| 2043 SprayArchDoor | bare, 1.10 x 2.36 m, arch, rise 0.50 m | |
| 2044 BattenedHatch | hole of 1.60 x 1.30 m in the paving | clear 1.20 x 0.90 m, rim 0.34 m high |
| 2045 ClinkerSlider | bare, 1.30 x 2.30 m | 2.30 m of free wall to the right of the middle |
| 2046 SaltWornPortal | wall gap of 1.96 x 2.62 m | passage of 1.16 x 2.24 m with one flood board in place |
| 2047 RopeCarvedFrame | around a bare opening of 1.16 x 2.24 m | |
| 2048 HauledShutter | bare, 0.80 x 0.90 m | 2.25 m of free wall above the sill |
| 2049 StormBoardShop | bare, 2.44 x 1.90 m, sill 0.5 to 0.7 m | |
| 2050 FinnedClerestory | bare, 0.70 x 2.20 m | mirror the actor for the other wind side |
| 2051 DeadlightWindow | round, 0.64 m | |
| 2052 GuardedLeadedWindow | 1.00 x 1.70 m, arch, rise 0.30 m | with or without a surround |
| 2053 StormCasement | bare, 1.00 x 1.40 m | |
| 2054 StormShutterPair | 1.00 x 1.40 m | |
| 2055 BarredShutter, 2056 CopperLouver | 1.00 x 1.30 m; bare, 1.00 x 1.20 m | 2056 has no glass |
| 2057 WindbreakLedge | sills up to 1.24 m wide | |
| 2058 StormGlassPanel | roof grid of 1.00 x 2.00 m | |
| 2059 BasketGrille | in front of up to 1.00 x 1.30 m | |
| 2060 HoodedTransom | bare, 1.20 x 0.46 m | over doors of 1.20 m |
| 2541 PatchedPlankDoor | 1.12 x 2.24 m | with a stone surround |
| 2542 MendedWarehouseDoor | bare, 2.00 x 2.50 m | |
| 2543 RestoredArchDoor | 1.20 x 2.40 m, arch, rise 0.26 m | with a stone surround |
| 2544 ReboardedHatch | hole of 1.40 x 1.20 m in the paving | clear 1.20 x 1.00 m |
| 2545 HalfRebuiltSlider | bare, 2.00 x 2.50 m | 3.35 m of free wall to the right of the middle |
| 2546 PiecedPortal | wall gap of 2.00 x 2.62 m | leaves 1.16 x 2.24 m |
| 2547 SplicedCarvedFrame | around a bare opening of 1.16 x 2.24 m | |
| 2548 ResizedKitchenWindow | bare, 0.90 x 1.30 m | z = 0 is the new sill, 0.40 m above the lower edge of the hole |
| 2549 ReglazedDisplay | bare, 2.44 x 1.90 m | same hole as 2049 |
| 2550 SplintedClerestory | bare, 0.74 x 2.10 m | 0.56 m of free wall above for the stove pipe |
| 2551 SegmentedRoundWindow | round, 0.80 m | |
| 2552 MixedLeadedWindow | bare, 1.10 x 1.70 m, arch, rise 0.36 m | two foot stones reach 0.15 m into the wall |
| 2553 MendedCasement | bare, 1.04 x 1.34 m | same hole as 1553 |
| 2554 OddShutterPair | 1.00 x 1.30 m | |
| 2555 SplintedShutterPair | 1.00 x 1.40 m | |
| 2556 MendedBlind | bare, 1.00 x 1.30 m | no glass |
| 2557 StrappedLedge | sills up to 1.10 m wide | |
| 2558 MixedGlassPanel | roof grid of 1.00 x 2.00 m | |
| 2559 CollaredGrille | in front of up to 1.00 x 1.30 m | |
| 2560 RehungTransom | bare, 1.20 x 0.46 m | over doors of 1.20 m |

## What is different

| Subject | V4, courtyard | V5, coast | V6, repaired |
|---|---|---|---|
| Plank door | 1541: two half leaves; the lower one keeps the hens out | 2041: two layers, boards in a chevron, tarred seal, lead hood | 2541: boards from three doors, pieced feet, lead patch, lengthened strap |
| Warehouse doors | 1542: open slats above, slanting boards below | 2042: copper sheathing, three flood boards, drop bar inside | 2542: one leaf half new, one red with a diagonal flat iron, splinted post |
| Town door | 1543: one arched leaf in a tiled reveal, leaf carving | 2043: steep arch under a copper hood, port light | 2543: panel door with a new bottom rail, one plain panel, odd pane |
| Cellar hatch | 1544: garden bench, the seat is the hatch | 2044: raised rim with two lift-out boards and a wedged canvas | 2544: sloping kerb with three new blocks, leaves half reboarded |
| Sliding door | 1545: two glazed leaves on brass floor rails | 2045: boards lapped like a boat, rail under a copper hood | 2545: old and new half joined, rail lengthened, two different wheels |
| Stone door frame | 1546: lamp niche and planting pocket | 2046: stones eaten by salt, slots for flood boards | 2546: one jamb rebuilt in small stones, lintel on a T-iron |
| Carved frame | 1547: trellis with wisteria | 2047: carved rope, knot and shells | 2547: reeded posts, renewed parts left plain |
| Kitchen window | 1548: lower shutter becomes a counter on chains | 2048: shutter hauled up on a rope | 2548: opening made smaller when the floor was raised |
| Display window | 1549: two leaves fold away, sill is the counter | 2049: four tall lights, storm boards and an iron bar | 2549: one big new pane, one field boarded with cupboard doors |
| Clerestory | 1550: screen of turned spindles | 2050: four slanting copper fins | 2550: stove pipe through one light, splinted post |
| Round window | 1551: six coloured petals | 2051: cast brass ring with an iron storm lid | 2551: rim of six pinned pieces, one pane of lead |
| Leaded window | 1552: leaf branch over six-sided panes | 2052: upright panes behind a woven guard | 2552: old diamonds below, panes from another window above |
| Casement | 1553: opens into the room, flower rail on the sill | 2053: second storm sash on two hooks | 2553: two leaves from two houses |
| Open shutters | 1554: arched louvred leaves with a turning leaf catch | 2054: thick boards, lead cap, long wind hooks | 2554: one louvred, one plank leaf |
| Closed shutters | 1555: leaf-shaped holes that let light through | 2055: boards at an angle behind an iron bar | 2555: splints, wooden hooks and bar |
| Louver blind | 1556: hangs from the head and is pushed out on props | 2056: six wide copper blades with a link bar | 2556: old and new blades mixed, two out of line |
| Planter ledge | 1557: tiled trough with herbs | 2057: bleached box with glass wind screens | 2557: broken stone trough in iron bands |
| Glass roof | 1558: free-standing louvred lantern | 2058: lapped thick panes under wire | 2558: panes of all lengths, copper and lead patches |
| Window grille | 1559: two iron climbers with leaves | 2059: woven flat iron with a belly for pots | 2559: broken bars in collars |
| Transom window | 1560: cut-out waves, middle panel turns | 2060: steep copper hood, flap leans in | 2560: sash hung from the other side, board with holes |
