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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1541_CourtDoor_Frame | primary | 1.47 x 0.33 x 2.5 | one-off | 2,440 | 5 | middle of the opening on the outer wall face, floor level |
| ORRA-1541_CourtDoor_LowerLeaf | companion | 0.99 x 0.14 x 1.08 | one-off | 2,478 | 1 | hinge axis; the leaf runs along +X when closed |
| ORRA-1541_CourtDoor_UpperLeaf | companion | 0.98 x 0.15 x 1.05 | one-off | 2,112 | 1 | hinge axis, 12 mm under the lower edge |
| ORRA-1542_SlattedYardDoor_Frame | primary | 2.37 x 0.44 x 2.89 | one-off | 1,736 | 6 | middle of the opening on the outer wall face, floor level |
| ORRA-1542_SlattedYardDoor_LeafLeft | companion | 0.94 x 0.09 x 2.51 | one-off | 2,444 | 1 | hinge axis at floor level; the leaf starts 12 mm higher |
| ORRA-1542_SlattedYardDoor_LeafRight | companion | 0.92 x 0.11 x 2.5 | one-off | 2,434 | 1 | hinge axis at floor level; the leaf starts 12 mm higher |
| ORRA-1543_TiledArchDoor_Frame | primary | 1.64 x 0.33 x 2.71 | one-off | 2,238 | 6 | middle of the opening on the outer wall face, floor level |
| ORRA-1543_TiledArchDoor_Leaf | companion | 1.08 x 0.17 x 2.34 | one-off | 4,076 | 2 | hinge axis at floor level, on the room side; the leaf runs along +X when closed |
| ORRA-1544_BenchHatch_Box | primary | 1.64 x 0.87 x 2.33 | one-off | 3,564 | 5 | middle of the back edge on the wall, ground level |
| ORRA-1544_BenchHatch_Lid | companion | 0.8 x 0.84 x 0.08 | one-off | 1,590 | 1 | hinge axis at the back edge, middle of the lid |
| ORRA-1545_GlazedSlidingDoor_Frame | primary | 2.48 x 0.34 x 2.75 | one-off | 1,732 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-1545_GlazedSlidingDoor_Leaf | companion | 1.06 x 0.05 x 2.35 | one-off | 4,328 | 1 | middle of the leaf on top of its rail |
| ORRA-1546_NichePortal | primary | 2.11 x 0.48 x 2.79 | one-off | 3,772 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-1547_TrellisFrame | primary | 2.5 x 0.3 x 2.72 | one-off | 18,830 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-1548_ServingWindow_Frame | primary | 1.15 x 0.39 x 1.24 | one-off | 7,784 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1548_ServingWindow_Counter | companion | 1.04 x 0.47 x 0.5 | one-off | 4,872 | 1 | hinge axis at the wall, 18 mm above the hinge pin; modelled let down as a counter |
| ORRA-1548_ServingWindow_ShutterLeft | companion | 0.48 x 0.05 x 0.38 | one-off | 1,170 | 1 | hinge line, lower edge; modelled closed |
| ORRA-1548_ServingWindow_ShutterRight | companion | 0.48 x 0.05 x 0.38 | one-off | 1,170 | 1 | hinge line, lower edge; modelled closed |
| ORRA-1549_FoldingShopWindow_Frame | primary | 2.78 x 0.41 x 2.91 | one-off | 3,500 | 5 | middle of the opening on the outer wall face, floor level |
| ORRA-1549_FoldingShopWindow_FirstLeaf | companion | 0.57 x 0.06 x 1.95 | one-off | 800 | 1 | hinge line, lower edge; the leaf runs along +X when closed |
| ORRA-1549_FoldingShopWindow_SecondLeaf | companion | 0.56 x 0.17 x 1.96 | one-off | 1,464 | 1 | hinge line, lower edge; the leaf runs along +X when closed |
| ORRA-1550_LatticeClerestory | primary | 0.85 x 0.24 x 2.45 | one-off | 14,120 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1551_PetalWindow | primary | 1.06 x 0.2 x 1.06 | one-off | 5,472 | 2 | middle of the window on the outer wall face |
| ORRA-1552_BranchLeadedWindow | primary | 1.38 x 0.24 x 1.86 | one-off | 18,778 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1553_InwardCasement_Frame | primary | 1.19 x 0.25 x 1.46 | one-off | 6,264 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1553_InwardCasement_LeafLeft | companion | 0.47 x 0.12 x 0.92 | one-off | 1,500 | 1 | hinge line on the room side, lower edge; modelled closed |
| ORRA-1553_InwardCasement_LeafRight | companion | 0.45 x 0.07 x 0.92 | one-off | 1,184 | 1 | hinge line on the room side, lower edge; modelled closed |
| ORRA-1554_ArchedLouverPair_Left | primary | 0.53 x 0.05 x 1.42 | one-off | 2,837 | 1 | hinge line, lower edge; modelled closed |
| ORRA-1554_ArchedLouverPair_Right | companion | 0.53 x 0.05 x 1.41 | one-off | 2,837 | 1 | hinge line, lower edge; modelled closed |
| ORRA-1554_ArchedLouverPair_LeafCatch | companion | 0.06 x 0.1 x 0.12 | one-off | 252 | 1 | on the wall face, axis of the catch |
| ORRA-1555_PiercedShutter_Left | primary | 0.5 x 0.07 x 1.21 | one-off | 1,248 | 1 | hinge line, lower edge; modelled closed |
| ORRA-1555_PiercedShutter_Right | companion | 0.48 x 0.07 x 1.21 | one-off | 1,308 | 1 | hinge line, lower edge; modelled closed |
| ORRA-1556_PushOutLouver_Head | primary | 1.1 x 0.09 x 1.4 | one-off | 1,216 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1556_PushOutLouver_Screen | companion | 1.02 x 0.06 x 1.2 | one-off | 5,388 | 1 | hinge axis under the head; modelled hanging down, closed |
| ORRA-1556_PushOutLouver_Prop | companion | 0.02 x 0.03 x 0.51 | one-off | 236 | 1 | lower eye |
| ORRA-1557_TileTroughLedge | primary | 1.28 x 0.44 x 0.9 | one-off | 11,780 | 3 | middle of the back edge on the wall, underside of the trough |
| ORRA-1558_RoofLantern_Body | primary | 1.4 x 1.4 x 1.33 | one-off | 4,656 | 2 | middle of the kerb, at roof level |
| ORRA-1558_RoofLantern_Flap | companion | 0.59 x 0.34 x 0.3 | one-off | 772 | 1 | hinge axis at the upper edge; the slope of the roof is part of the mesh |
| ORRA-1559_ClimberGrille | primary | 1.25 x 0.1 x 1.52 | one-off | 5,032 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1560_FretTransom_Frame | primary | 1.16 x 0.12 x 0.46 | one-off | 3,968 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-1560_FretTransom_TurnPanel | companion | 0.37 x 0.05 x 0.34 | one-off | 2,026 | 1 | turning pin, middle of the panel |
| ORRA-2041_StormDoor_Frame | primary | 1.53 x 0.57 x 2.62 | one-off | 2,502 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-2041_StormDoor_Leaf | companion | 0.99 x 0.16 x 2.11 | one-off | 3,066 | 1 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-2042_SeaGateDoors_Frame | primary | 2.79 x 0.5 x 3.31 | one-off | 3,558 | 6 | middle of the opening on the outer wall face, floor level |
| ORRA-2042_SeaGateDoors_LeafLeft | companion | 1.07 x 0.18 x 2.65 | one-off | 5,118 | 1 | hinge axis at floor level; the leaf starts 16 mm higher |
| ORRA-2042_SeaGateDoors_LeafRight | companion | 1.04 x 0.18 x 2.65 | one-off | 5,072 | 1 | hinge axis at floor level; the leaf starts 16 mm higher |
| ORRA-2042_SeaGateDoors_FloodBoard | companion | 2.44 x 0.09 x 0.3 | one-off | 850 | 1 | middle of the lower edge, middle of the board thickness |
| ORRA-2042_SeaGateDoors_Bar | companion | 1.72 x 0.06 x 0.15 | one-off | 452 | 1 | middle of the bar |
| ORRA-2043_SprayArchDoor_Frame | primary | 1.33 x 0.42 x 2.61 | one-off | 2,020 | 6 | middle of the opening on the outer wall face, floor level |
| ORRA-2043_SprayArchDoor_Leaf | companion | 0.92 x 0.16 x 2.24 | one-off | 3,944 | 2 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-2044_BattenedHatch_Coaming | primary | 1.68 x 1.37 x 1.14 | one-off | 3,584 | 8 | middle of the hatch, ground level |
| ORRA-2044_BattenedHatch_Cover | companion | 0.6 x 0.89 x 0.08 | one-off | 764 | 1 | middle of the board, underside; lies on the ledges of the coaming |
| ORRA-2044_BattenedHatch_Tarpaulin | companion | 1.47 x 1.17 x 0.21 | one-off | 6,532 | 1 | middle of the hatch, top of the coaming |
| ORRA-2045_ClinkerSlider_Track | primary | 3.19 x 0.51 x 2.99 | one-off | 4,216 | 1 | middle of the opening on the outer wall face, floor level |
| ORRA-2045_ClinkerSlider_Leaf | companion | 1.49 x 0.14 x 2.67 | one-off | 4,702 | 1 | middle of the leaf at floor level, in the plane of the rail |
| ORRA-2046_SaltWornPortal | primary | 2.31 x 0.47 x 2.83 | one-off | 4,468 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-2047_RopeCarvedFrame | primary | 1.64 x 0.14 x 2.51 | one-off | 13,858 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-2048_HauledShutter_Window | primary | 1.11 x 0.39 x 2.38 | one-off | 3,620 | 4 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2048_HauledShutter_Leaf | companion | 0.89 x 0.09 x 1.04 | one-off | 2,148 | 1 | middle of the lower edge |
| ORRA-2049_StormBoardShop_Window | primary | 2.97 x 0.66 x 2.39 | one-off | 5,456 | 5 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2049_StormBoardShop_Board | companion | 2.6 x 0.07 x 0.64 | one-off | 1,090 | 1 | middle of the lower edge, middle of the thickness |
| ORRA-2049_StormBoardShop_Bar | companion | 2.86 x 0.02 x 0.12 | one-off | 344 | 1 | middle of the bar |
| ORRA-2050_FinnedClerestory | primary | 1.08 x 0.48 x 2.56 | one-off | 3,504 | 7 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2051_DeadlightWindow_Ring | primary | 0.8 x 0.23 x 0.78 | one-off | 3,080 | 1 | middle of the window on the outer wall face |
| ORRA-2051_DeadlightWindow_Lid | companion | 0.79 x 0.09 x 0.7 | one-off | 2,076 | 1 | hinge axis left of the window; modelled closed |
| ORRA-2052_GuardedLeadedWindow | primary | 1.01 x 0.21 x 1.7 | one-off | 25,268 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2053_StormCasement_Window | primary | 1.26 x 0.34 x 1.69 | one-off | 4,392 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2053_StormCasement_StormSash | companion | 1.03 x 0.09 x 1.46 | one-off | 1,704 | 1 | axis of the hooks above the window |
| ORRA-2054_StormShutterPair_Left | primary | 0.51 x 0.08 x 1.37 | one-off | 1,872 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2054_StormShutterPair_Right | companion | 0.51 x 0.08 x 1.37 | one-off | 1,872 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2054_StormShutterPair_WindHook | companion | 0.29 x 0.05 x 0.09 | one-off | 602 | 1 | on the wall face, middle of the plate |
| ORRA-2055_BarredShutter_Left | primary | 0.53 x 0.07 x 1.27 | one-off | 1,444 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2055_BarredShutter_Right | companion | 0.51 x 0.07 x 1.27 | one-off | 1,356 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2055_BarredShutter_Bar | companion | 0.72 x 0.03 x 0.09 | one-off | 316 | 1 | middle of the bar |
| ORRA-2056_CopperLouver_Frame | primary | 1.09 x 0.29 x 1.32 | one-off | 2,152 | 4 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2056_CopperLouver_Blade | companion | 0.88 x 0.05 x 0.19 | one-off | 552 | 1 | turning axis in the middle of the blade; modelled closed |
| ORRA-2056_CopperLouver_Link | companion | 0.03 x 0.04 x 0.93 | one-off | 584 | 1 | eye of the lowest blade |
| ORRA-2057_WindbreakLedge | primary | 1.38 x 0.32 x 1.07 | one-off | 10,016 | 5 | middle of the back edge on the wall, underside of the box |
| ORRA-2058_StormGlassPanel | primary | 1 x 2.03 x 0.11 | 1 x 0 x 2 | 9,414 | 1 | middle of the lower edge, underside; the slope rises towards +Y |
| ORRA-2059_BasketGrille | primary | 1.28 x 0.22 x 1.49 | one-off | 7,688 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2060_HoodedTransom_Frame | primary | 1.41 x 0.52 x 0.69 | one-off | 1,588 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2060_HoodedTransom_Flap | companion | 1.05 x 0.08 x 0.31 | one-off | 1,084 | 1 | hinge axis at the lower edge |
| ORRA-2541_PatchedPlankDoor_Frame | primary | 1.12 x 0.33 x 2.35 | one-off | 1,372 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-2541_PatchedPlankDoor_Leaf | companion | 0.94 x 0.13 x 2.11 | one-off | 3,900 | 1 | hinge axis at floor level; the leaf runs along +X when closed |
| ORRA-2542_MendedWarehouseDoor_Frame | primary | 2.41 x 0.47 x 2.94 | one-off | 2,733 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-2542_MendedWarehouseDoor_LeafLeft | companion | 0.92 x 0.11 x 2.34 | one-off | 3,976 | 1 | hinge axis at floor level; the leaf starts 16 mm higher |
| ORRA-2542_MendedWarehouseDoor_LeafRight | companion | 0.89 x 0.11 x 2.34 | one-off | 3,517 | 1 | hinge axis at floor level; the leaf starts 16 mm higher |
| ORRA-2543_RestoredArchDoor_Frame | primary | 1.2 x 0.33 x 2.51 | one-off | 1,444 | 6 | middle of the opening on the outer wall face, floor level |
| ORRA-2543_RestoredArchDoor_Leaf | companion | 1.03 x 0.16 x 2.29 | one-off | 4,452 | 2 | hinge axis at floor level, on the room side; the leaf runs along +X when closed |
| ORRA-2544_ReboardedHatch_Kerb | primary | 1.5 x 1.31 x 1 | one-off | 1,946 | 4 | middle of the hatch, ground level |
| ORRA-2544_ReboardedHatch_LeafLeft | companion | 0.61 x 1.03 x 0.08 | one-off | 2,288 | 1 | hinge axis, middle of its length; modelled level (the kerb slopes: pitch the actor by the slope) |
| ORRA-2544_ReboardedHatch_LeafRight | companion | 0.59 x 1.03 x 0.07 | one-off | 1,634 | 1 | hinge axis, middle of its length; modelled level (the kerb slopes: pitch the actor by the slope) |
| ORRA-2545_HalfRebuiltSlider_Track | primary | 4.58 x 0.49 x 3.16 | one-off | 4,545 | 1 | middle of the opening on the outer wall face, floor level |
| ORRA-2545_HalfRebuiltSlider_Leaf | companion | 2.2 x 0.15 x 2.85 | one-off | 8,619 | 1 | middle of the leaf at floor level, in the plane of the rail |
| ORRA-2546_PiecedPortal | primary | 2.24 x 0.47 x 2.79 | one-off | 4,768 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-2547_SplicedCarvedFrame | primary | 1.61 x 0.13 x 2.47 | one-off | 3,472 | 3 | middle of the opening on the outer wall face, floor level |
| ORRA-2548_ResizedKitchenWindow_Frame | primary | 1.09 x 0.28 x 1.45 | one-off | 2,198 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2548_ResizedKitchenWindow_LeafOld | companion | 0.36 x 0.08 x 0.76 | one-off | 1,070 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2548_ResizedKitchenWindow_LeafNew | companion | 0.36 x 0.08 x 0.76 | one-off | 684 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2549_ReglazedDisplay | primary | 2.87 x 0.41 x 2.35 | one-off | 7,400 | 4 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2550_SplintedClerestory | primary | 0.91 x 0.63 x 2.74 | one-off | 6,746 | 2 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2551_SegmentedRoundWindow | primary | 0.97 x 0.19 x 0.98 | one-off | 2,161 | 1 | middle of the window on the outer wall face |
| ORRA-2552_MixedLeadedWindow | primary | 1.4 x 0.3 x 1.79 | one-off | 8,074 | 3 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2553_MendedCasement_Frame | primary | 1.29 x 0.29 x 1.56 | one-off | 2,092 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2553_MendedCasement_LeafOld | companion | 0.47 x 0.08 x 1.2 | one-off | 1,380 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2553_MendedCasement_LeafOther | companion | 0.45 x 0.08 x 1.2 | one-off | 978 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2554_OddShutterPair_Left | primary | 0.51 x 0.06 x 1.27 | one-off | 2,416 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2554_OddShutterPair_Right | companion | 0.51 x 0.07 x 1.27 | one-off | 1,986 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2555_SplintedShutterPair_Left | primary | 0.54 x 0.1 x 1.37 | one-off | 2,156 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2555_SplintedShutterPair_Right | companion | 0.51 x 0.1 x 1.37 | one-off | 2,012 | 1 | hinge line, lower edge; modelled closed |
| ORRA-2555_SplintedShutterPair_Bar | companion | 0.75 x 0.06 x 0.2 | one-off | 722 | 1 | middle of the bar |
| ORRA-2556_MendedBlind_Frame | primary | 1 x 0.07 x 1.3 | one-off | 2,978 | 4 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2556_MendedBlind_BladeOld | companion | 0.89 x 0.01 x 0.08 | one-off | 220 | 1 | turning axis in the middle of the blade; modelled upright = shut |
| ORRA-2556_MendedBlind_BladeNew | companion | 0.89 x 0.02 x 0.08 | one-off | 272 | 1 | turning axis in the middle of the blade; modelled upright = shut |
| ORRA-2557_StrappedLedge | primary | 1.21 x 0.4 x 0.69 | one-off | 7,532 | 3 | middle of the back edge on the wall, underside of the trough |
| ORRA-2558_MixedGlassPanel | primary | 1 x 2.03 x 0.07 | 1 x 0 x 2 | 1,779 | 1 | middle of the lower edge, underside; the slope rises towards +Y |
| ORRA-2559_CollaredGrille | primary | 1.24 x 0.09 x 1.51 | one-off | 5,366 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2560_RehungTransom_Frame | primary | 1.39 x 0.26 x 0.62 | one-off | 1,488 | 1 | middle of the opening width on the outer wall face, z = 0 on the sill |
| ORRA-2560_RehungTransom_Sash | companion | 1.05 x 0.11 x 0.32 | one-off | 1,172 | 1 | hinge axis at the upper edge |

### Notes per asset

* **ORRA-1541_CourtDoor_Frame**: Frame, tiled reveal and tile band for a bare opening of 1.16 x 2.24 m. One hinge line carries two separate leaves.
* **ORRA-1541_CourtDoor_LowerLeaf**: Lower half with a shelf on top. Keeps hens out while the upper half stands open. The strip on the shelf stops the upper leaf from behind, so the upper leaf opens first. Opens by up to -110 degrees about Z.
* **ORRA-1541_CourtDoor_UpperLeaf**: Upper half with nine panes; a brass bolt couples it to the lower half. The bolt is modelled drawn up. Opens by up to -125 degrees about Z, then it meets the edge of the reveal.
* **ORRA-1542_SlattedYardDoor_Frame**: Timber architrave with corner blocks and a cornice shelf on brackets, for a bare opening of 2.04 x 2.64 m.
* **ORRA-1542_SlattedYardDoor_LeafLeft**: Left leaf with cover strip and lock, opens first. Opens outwards by up to -105 degrees about Z. Slanting boards below, upright slats with open gaps of 60 mm above: the store behind it stays airy. ORRA-0042 is boarded over its full height.
* **ORRA-1542_SlattedYardDoor_LeafRight**: Right leaf with a foot bolt on the inside; closes first. Opens outwards by up to +105 degrees about Z. Slanting boards below, upright slats with open gaps of 60 mm above: the store behind it stays airy. ORRA-0042 is boarded over its full height.
* **ORRA-1543_TiledArchDoor_Frame**: Glazed tiles in cream and dark green round an arched opening of 1.24 x 2.44 m, rise 0.34 m. ORRA-0043 has a carved stone arch, ORRA-0543 two half-glazed leaves.
* **ORRA-1543_TiledArchDoor_Leaf**: One leaf that follows the arch, with a carved leaf branch in each tall panel and a knob in the middle. Opens inwards by up to 100 degrees about Z.
* **ORRA-1544_BenchHatch_Box**: Stone box over a cellar stair, used as a garden bench: back rest on the wall, air grille in front, two lids as the seat, two hook rods that hold the lids open. The first three treads and the cheeks reach 0.84 m down; the stair below is not included. Needs a hole of 1.3 x 0.7 m in the paving.
* **ORRA-1544_BenchHatch_Lid**: Seat boards with two iron straps and a sunk ring. Two lids per bench; opens by up to -62 degrees about X; the hook rod on the wall catches the ring and holds it.
* **ORRA-1545_GlazedSlidingDoor_Frame**: Frame with two brass floor rails and wooden guides under the head, dark green tile band, for a bare opening of 2.20 x 2.50 m. ORRA-0045 hangs from an iron rail in front of the wall.
* **ORRA-1545_GlazedSlidingDoor_Leaf**: Used twice: front leaf at x = -0.483 m, back leaf at +0.483 m when closed; each slides 0.97 m. Brass rollers, sunk pulls, twenty panes.
* **ORRA-1546_NichePortal**: Fills a wall gap of 1.96 x 2.58 m and leaves a door place of 1.16 x 2.24 m for ORRA-0041, ORRA-1541 or ORRA-2541. Lamp niche on the right, planting pocket on the left. The lamp is a model only, without a light source.
* **ORRA-1547_TrellisFrame**: Carved posts and arched head round a bare opening of 1.16 x 2.24 m, with a diamond trellis of 0.54 m on each side and a wisteria that climbs from the left. The plant is part of the mesh; its leaves are closed little shapes without alpha.
* **ORRA-1548_ServingWindow_Frame**: For a bare opening of 0.94 x 0.86 m. One half slides behind the other. Bunches of herbs hang from a rail above.
* **ORRA-1548_ServingWindow_Counter**: Lower shutter that is let down on two chains and serves as a counter 0.45 m deep. +90 degrees about X closes the lower half of the window (hide the chains then: they are part of this mesh).
* **ORRA-1548_ServingWindow_ShutterLeft**: Small panelled shutter for the upper half, left. Opens flat against the wall (-174 degrees about Z).
* **ORRA-1548_ServingWindow_ShutterRight**: Small panelled shutter for the upper half, right. Opens flat against the wall (+174 degrees about Z).
* **ORRA-1549_FoldingShopWindow_Frame**: For a bare opening of 2.44 x 2.70 m down to the floor. The breast is tiled, the sill 0.40 m deep: it is the counter. The left half opens completely, because its two leaves fold together; the right half is fixed.
* **ORRA-1549_FoldingShopWindow_FirstLeaf**: First leaf, hangs on the jamb. Opens outwards by up to -90 degrees about Z; the second leaf then lies against it.
* **ORRA-1549_FoldingShopWindow_SecondLeaf**: Second leaf, hangs on the `fold` point of the first; 180 degrees about Z lays it onto the first.
* **ORRA-1550_LatticeClerestory**: For a bare opening of 0.66 x 2.24 m. A screen of turned spindles stands in front of the glass and keeps the room private; the light above it is clear.
* **ORRA-1551_PetalWindow**: For a round opening of 0.86 m. Six petals in sea-green and amber glass round a clear middle, painted cream, with its own moulded ring on the wall. Fixed; ORRA-0051 opens.
* **ORRA-1552_BranchLeadedWindow**: For a bare arched opening of 1.14 x 1.74 m, rise 0.36 m. A leaf branch in sea-green and amber glass climbs over a ground of six-sided panes; dark green tiles round the opening.
* **ORRA-1553_InwardCasement_Frame**: For a bare opening of 1.04 x 1.34 m. Leaves open into the room, so the tiled sill can carry flower pots behind a low iron rail. Fixed light above. ORRA-0053 opens outwards.
* **ORRA-1553_InwardCasement_LeafLeft**: Left leaf with the rod bolt and cover strip; opens first. Opens into the room by up to +110 degrees about Z.
* **ORRA-1553_InwardCasement_LeafRight**: Right leaf. Opens into the room by up to -110 degrees about Z.
* **ORRA-1554_ArchedLouverPair_Left**: Left leaf for an arched window of 1.04 x 1.44 m, rise 0.26 m; a brass rod moves the lower louvres. Meant to stand open: -174 degrees about Z lays it on the wall. ORRA-0054 has a square head.
* **ORRA-1554_ArchedLouverPair_Right**: Right leaf for an arched window of 1.04 x 1.44 m, rise 0.26 m; a brass rod moves the lower louvres. Meant to stand open: +174 degrees about Z lays it on the wall. ORRA-0054 has a square head.
* **ORRA-1554_ArchedLouverPair_LeafCatch**: Turning catch in the shape of a leaf. Holds an open shutter; turn it by 90 degrees about Y to free the leaf.
* **ORRA-1555_PiercedShutter_Left**: Left leaf with the cover strip. Six leaf-shaped openings are real holes: light falls through into the room when the pair is closed. For 0.94 x 1.24 m.
* **ORRA-1555_PiercedShutter_Right**: Right leaf with a brass turn button. Six leaf-shaped openings are real holes: light falls through into the room when the pair is closed. For 0.94 x 1.24 m.
* **ORRA-1556_PushOutLouver_Head**: Casing on the wall round a bare opening of 0.94 x 1.24 m, with hinges at the head and sockets for two iron props.
* **ORRA-1556_PushOutLouver_Screen**: Louvre screen that hangs from the head and is pushed out at the foot: shade and a view down into the courtyard. About X from 0 (closed) to -35 degrees. Two brass rods on the inside carry the louvres; the louvres are part of this mesh.
* **ORRA-1556_PushOutLouver_Prop**: Iron prop, 0.48 m between the eyes; two per screen.
* **ORRA-1557_TileTroughLedge**: Stone trough covered with dark green and cream tiles on two curved timber brackets, planted with herbs, lavender-like spikes and trailing green. Set it 0.12 to 0.40 m under a sill.
* **ORRA-1558_RoofLantern_Body**: Free-standing pyramid of glass on louvred sides, for the flat roof over a stair or a covered yard. Needs a roof opening of 1.10 x 1.10 m. Warm air leaves through the louvres. ORRA-0058 is a flat panel that lies in a roof slope.
* **ORRA-1558_RoofLantern_Flap**: Flap in the front face of the lantern, for cleaning the glass. Opens by up to -50 degrees about X.
* **ORRA-1559_ClimberGrille**: Flat grille 60 mm in front of the wall, 1.20 x 1.46 m, for a window up to 1.10 x 1.40 m. Two forged stems with hammered leaves climb through plain bars; clear gaps 0.19 m. ORRA-0559 is a plain grille of twisted bars inside the reveal.
* **ORRA-1560_FretTransom_Frame**: Fits over the doors of 1.16 m width. Two fixed fields with cut-out waves in front of glass; the middle one turns on an upright pin.
* **ORRA-1560_FretTransom_TurnPanel**: Turns by 90 degrees about Z to let the warm air out.
* **ORRA-2041_StormDoor_Frame**: Frame with 90 mm posts, a tarred rope in the rebate and a lead hood on two brackets, for an opening of 1.20 x 2.26 m.
* **ORRA-2041_StormDoor_Leaf**: Two layers: boards laid in a chevron on a framed back, 56 mm thick, with two sliding bolts, modelled drawn back. The points look down, so spray runs to the middle and off the drip board. Opens by up to -110 degrees about Z.
* **ORRA-2042_SeaGateDoors_Frame**: Frame of bleached timber for a bare opening of 2.30 x 2.80 m, with iron guides for three flood boards, a copper hood and two hook rods, which hold the leaves open and hang in their rings here. Lift the boards out before the doors swing.
* **ORRA-2042_SeaGateDoors_LeafLeft**: Left leaf with lock and cover strips. Bleached boards on ledges and braces, copper sheathing up to 0.98 m, hooks on the inside for the drop bar. Opens outwards by up to 118 degrees; beyond that it meets the guides of the flood boards.
* **ORRA-2042_SeaGateDoors_LeafRight**: Right leaf with a foot bolt on the inside, modelled drawn up; closes first. Bleached boards on ledges and braces, copper sheathing up to 0.98 m, hooks on the inside for the drop bar. Opens outwards by up to 118 degrees; beyond that it meets the guides of the flood boards.
* **ORRA-2042_SeaGateDoors_FloodBoard**: One of three boards in the guides, 2.44 x 0.30 m, with a tarred rope under its lower edge. Stack by 0.30 m.
* **ORRA-2042_SeaGateDoors_Bar**: Drop bar for the inside of the closed leaves, 1.72 m; lies in four hooks at 1.25 m.
* **ORRA-2043_SprayArchDoor_Frame**: Arched frame under a copper hood on two iron brackets, for an opening of 1.10 x 2.36 m, rise 0.50 m.
* **ORRA-2043_SprayArchDoor_Leaf**: Leaf that follows the arch: copper sheathing up to 0.96 m, brass port light of 0.25 m at eye height. Opens outwards by up to -95 degrees about Z, then its head meets the copper hood.
* **ORRA-2044_BattenedHatch_Coaming**: Raised timber coaming on a stone kerb, built like the hatch of a boat: spray and shallow flood water stay out. Hooks on all sides hold iron battens. Clear opening 1.20 x 0.90 m; the stair is only started, 0.80 m deep.
* **ORRA-2044_BattenedHatch_Cover**: Half of the hatch cover; used twice. Lifts out, there is no hinge.
* **ORRA-2044_BattenedHatch_Tarpaulin**: Waxed canvas over the closed hatch, held down by four iron battens and ten wooden wedges. Hide this mesh when the hatch is open.
* **ORRA-2045_ClinkerSlider_Track**: Flat iron rail in front of the wall under a copper hood, bleached lining and casing, iron guide posts at the foot, for a bare opening of 1.30 x 2.30 m. The leaf slides 1.50 m towards +X.
* **ORRA-2045_ClinkerSlider_Leaf**: Boards overlap like the side of a boat and shed the spray. Hangs on two grooved wheels.
* **ORRA-2046_SaltWornPortal**: Fills a wall gap of 1.96 x 2.62 m; door place 1.16 x 2.24 m. The stones are eaten away most between 0.3 and 1.4 m. Slots 62 mm wide in both jambs take flood boards; the lowest board is in place and part of the mesh (step over it: 0.26 m). No door leaf: use it as a passage or put a leaf on the inside.
* **ORRA-2047_RopeCarvedFrame**: Bleached timber carved as a laid rope that runs up both posts and meets in a knot over the door, with a shell on each corner block and a lead cap. For a bare opening of 1.16 x 2.24 m.
* **ORRA-2048_HauledShutter_Window**: For a bare opening of 0.80 x 0.90 m; needs 2.25 m of free wall above the sill. The shutter runs in grooves and is hauled up with a rope over two pulleys.
* **ORRA-2048_HauledShutter_Leaf**: Slides up by 1.01 m. Down = shut.
* **ORRA-2049_StormBoardShop_Window**: Four tall lights under a deep lead hood, for a bare opening of 2.44 x 1.90 m. Three storm boards sit in slots behind the casing: the right end goes in first, because that slot is 60 mm deeper, then the board moves back to the left; an iron bar holds them. Sill height as you like, 0.5 to 0.7 m is usual.
* **ORRA-2049_StormBoardShop_Board**: One of three boards, 2.60 x 0.65 m. Stack by 0.65 m; lean them on a wall when they are not in use.
* **ORRA-2049_StormBoardShop_Bar**: Iron bar in front of the storm boards.
* **ORRA-2050_FinnedClerestory**: For a bare opening of 0.70 x 2.20 m. Four fixed copper sheets stand at 28 degrees in front of the glass: spray from one side is caught, light and view stay. Mirror the actor for the other wind side.
* **ORRA-2051_DeadlightWindow_Ring**: Cast brass ring with thick glass for a round opening of 0.64 m in a wall of 0.16 m or more; clear glass 0.60 m.
* **ORRA-2051_DeadlightWindow_Lid**: Cast-iron storm lid with ribs and three butterfly bolts. Opens by up to -165 degrees about Z.
* **ORRA-2052_GuardedLeadedWindow**: For an arched opening of 1.00 x 1.70 m, rise 0.30 m, with or without a stone surround. Upright panes in half drop with an amber foot row; an iron guard with a net of woven wire keeps flying shingle and gulls off the glass.
* **ORRA-2053_StormCasement_Window**: Pair of casements with their casing and a lead hood, for a bare opening of 1.00 x 1.40 m. The casements are fixed in this mesh; ORRA-1053 and ORRA-1553 have leaves that open. Two hooks and four turning clips hold the storm sash in winter; the clips are modelled turned aside.
* **ORRA-2053_StormCasement_StormSash**: Second glazing for the winter. Hangs on two hooks, swings out at the foot by up to -30 degrees about X or lifts off; hide it for the summer.
* **ORRA-2054_StormShutterPair_Left**: Left leaf of thick boards for 1.00 x 1.40 m, with Z battens on the back that show when it stands open at -176 degrees, and a lead cap over the end grain.
* **ORRA-2054_StormShutterPair_Right**: Right leaf of thick boards for 1.00 x 1.40 m, with Z battens on the back that show when it stands open at +176 degrees, and a lead cap over the end grain.
* **ORRA-2054_StormShutterPair_WindHook**: Long hook that catches the ring of an open shutter, so that no gust can slam it. One per leaf; rotate by 180 degrees about Y for the other side.
* **ORRA-2055_BarredShutter_Left**: Left leaf with the cover strip. Solid storm shutter for 1.00 x 1.30 m, boards at an angle in a frame, long straps on the outer rails and a hook for the bar.
* **ORRA-2055_BarredShutter_Right**: Right leaf. Solid storm shutter for 1.00 x 1.30 m, boards at an angle in a frame, long straps on the outer rails and a hook for the bar.
* **ORRA-2055_BarredShutter_Bar**: Iron bar across both leaves; lift it out to open them.
* **ORRA-2056_CopperLouver_Frame**: Bleached frame lined with copper for a bare opening of 1.00 x 1.20 m; six wide blades turn on brass bearings and lap over each other when shut. For store rooms, wash houses and lofts without glass.
* **ORRA-2056_CopperLouver_Blade**: One of six blades, curved copper sheet with rolled edges. About X from 0 (closed, each blade laps 12 mm over the next) to -75 degrees (open, outer edge low, so rain runs off outwards).
* **ORRA-2056_CopperLouver_Link**: Link bar on the room side that moves all six blades together.
* **ORRA-2057_WindbreakLedge**: Bleached box with a lead rim on iron brackets, a glass screen at each end against the wind, planted with grass tufts and low cushions that stand salt. For sills up to 1.24 m wide.
* **ORRA-2058_StormGlassPanel**: Iron-framed roof glass, 1.00 x 2.00 m, with thick lapped panes and a wire guard against hail, shingle and shells dropped by gulls. Lay it in the roof slope and pitch the actor.
* **ORRA-2059_BasketGrille**: Grille woven from flat iron with a belly of 0.20 m at the foot, wide enough for a row of pots. Screwed to the wall over an opening of up to 1.00 x 1.30 m. ORRA-1559 is flat, ORRA-0559 sits in the reveal.
* **ORRA-2060_HoodedTransom_Frame**: Fits over the doors of 1.20 m width. A steep copper hood of 0.30 m keeps the rain out while the flap stands open for air.
* **ORRA-2060_HoodedTransom_Flap**: Flap that leans into the room: about X from 0 to -25 degrees.
* **ORRA-2541_PatchedPlankDoor_Frame**: Old frame for an opening of 1.12 x 2.24 m with new feet scarfed and pegged on at two heights, a new threshold and an iron angle in one corner.
* **ORRA-2541_PatchedPlankDoor_Leaf**: Plank door in blue paint: two boards replaced, one foot pieced, an upper board from another door, a block under the latch where the old lock tore out, a lead patch at the kick line and a lengthened strap. Opens outwards by up to -110 degrees about Z.
* **ORRA-2542_MendedWarehouseDoor_Frame**: Frame for an opening of 2.00 x 2.50 m: new head beam on old posts, one foot replaced, the other splinted with iron, the cracked lintel board held by a plate.
* **ORRA-2542_MendedWarehouseDoor_LeafLeft**: Left leaf: green upper half, new unpainted boards below, the old loading hatch boarded over, one strap shortened. Has the cover strip and opens first. Opens outwards by up to -105 degrees about Z.
* **ORRA-2542_MendedWarehouseDoor_LeafRight**: Right leaf in the older red paint with one new board and a flat iron from corner to corner against sagging. Opens outwards by up to +105 degrees about Z.
* **ORRA-2543_RestoredArchDoor_Frame**: Cream frame for an arched opening of 1.20 x 2.40 m, rise 0.26 m. One foot new, the other from a green door; the arch has a new middle piece held by two butterfly keys.
* **ORRA-2543_RestoredArchDoor_Leaf**: Red panel door kept in use: new bottom rail with iron angles, one plain replacement panel, a split panel closed with lead, the old lock plugged and a new one set higher, one odd pane. Opens inwards by up to 100 degrees about Z.
* **ORRA-2544_ReboardedHatch_Kerb**: Low stone kerb with a top that falls to the street: three new blocks at the corner a cart broke away, an iron cramp in front, the rim half renewed. Clear opening 1.20 x 1.00 m, stair started 0.64 m deep.
* **ORRA-2544_ReboardedHatch_LeafLeft**: Left leaf: old boards with one new board, a copper patch and the cover strip; opens first. On the kerb: pitch 7.0 degrees about X, then turn about its own Y axis by up to -100 degrees.
* **ORRA-2544_ReboardedHatch_LeafRight**: Right leaf, boarded anew on the old straps. On the kerb: pitch 7.0 degrees about X, then turn about its own Y axis by up to +100 degrees.
* **ORRA-2545_HalfRebuiltSlider_Track**: Rail for a bare opening of 2.00 x 2.50 m, lengthened once: the old rail and a newer green one meet at a bolted plate; board roof partly renewed. The leaf slides 2.15 m towards +X.
* **ORRA-2545_HalfRebuiltSlider_Leaf**: Two thirds are the old red door with upright boards, one third is new with level boards; a cover board hides the joint and iron plates bridge it on the back. The two wheels do not match.
* **ORRA-2546_PiecedPortal**: Fills a wall gap of 2.00 x 2.62 m and leaves a door place of 1.16 x 2.24 m. The left jamb is old, the right one was rebuilt in small stones; the cracked lintel rests on a T-iron and is bolted to a plate.
* **ORRA-2547_SplicedCarvedFrame**: Reeded posts with a leaf frieze, for a bare opening of 1.16 x 2.24 m. The lower right post, the right corner block and half of the cornice were renewed without the carving; two leaves of the frieze are gone.
* **ORRA-2548_ResizedKitchenWindow_Frame**: For a bare opening of 0.90 x 1.30 m: the lower 0.40 m were walled up when the kitchen floor was raised. z = 0 is the new sill, 0.40 m above the lower edge of the opening. New post in the middle, cracked lintel board held by an iron.
* **ORRA-2548_ResizedKitchenWindow_LeafOld**: Old left leaf in blue paint with three lights and an iron angle. Opens outwards by up to -95 degrees about Z.
* **ORRA-2548_ResizedKitchenWindow_LeafNew**: New right leaf, unpainted, one pane, with the brass catch of the old one. Opens outwards by up to +95 degrees about Z.
* **ORRA-2549_ReglazedDisplay**: Shop window for a bare opening of 2.44 x 1.90 m. Left field as it was, the middle one with a single new pane, lower right closed with boards from a cupboard door; the fascia was half renewed and joined with an iron plate.
* **ORRA-2550_SplintedClerestory**: For a bare opening of 0.74 x 2.10 m; the pipe reaches 0.56 m above it. Ten lights: one gave way to a copper sheet with a stove pipe, the broken middle post has a new foot and an iron splint, one cross bar is new.
* **ORRA-2551_SegmentedRoundWindow**: For a round opening of 0.80 m. Rim of six pinned segments, two of them new; an iron plate holds the broken crossing; eight panes, one green, one replaced by lead, one cracked. Fixed.
* **ORRA-2552_MixedLeadedWindow**: For an arched opening of 1.10 x 1.70 m, rise 0.36 m, with its own stone sill; the two foot stones let 0.15 m into the wall beside the opening can be hidden in a thicker wall. The old diamonds survive below a new cross bar, plain panes from another window fill the arch, holes and cracks are closed with lead.
* **ORRA-2553_MendedCasement_Frame**: Cream frame and casing for a bare opening of 1.04 x 1.34 m; new sill board and one pieced casing board, two iron splints, lead over a crack in the head.
* **ORRA-2553_MendedCasement_LeafOld**: Old left leaf with a new lower rail, iron angles, one green pane, one cracked pane closed with lead; has the cover strip and opens first. Opens outwards by up to -95 degrees about Z.
* **ORRA-2553_MendedCasement_LeafOther**: Right leaf from a blue window of another house; it was too short, so a strip was put on top. Opens outwards by up to +95 degrees about Z.
* **ORRA-2554_OddShutterPair_Left**: Left leaf: louvred, with a new lower rail, four new slats and an iron angle. For 1.00 x 1.30 m, stands open at -176 degrees. Uses the hooks ORRA-0054_Shutter_Pintle at heights 0.16 and 1.08 m.
* **ORRA-2554_OddShutterPair_Right**: Right leaf: a plank shutter from a wider window, sawn to size, with a painted flower and a new board over a hole. For 1.00 x 1.30 m, stands open at +176 degrees. Uses the hooks ORRA-0054_Shutter_Pintle at heights 0.16 and 1.08 m.
* **ORRA-2555_SplintedShutterPair_Left**: Left leaf with a pieced corner and the cover strip. Two splints hold the split boards; a wooden hook took the place of the lost iron one. For 1.00 x 1.40 m.
* **ORRA-2555_SplintedShutterPair_Right**: Right leaf with one new board. Two splints hold the split boards; a wooden hook took the place of the lost iron one. For 1.00 x 1.40 m.
* **ORRA-2555_SplintedShutterPair_Bar**: Wooden bar with a bit of rope, laid into the two hooks. Lift it out to open the shutters.
* **ORRA-2556_MendedBlind_Frame**: Frame flush with the wall face for a bare opening of 1.00 x 1.30 m; one foot and the lower rail are new, two corners have iron angles. Holds 14 blades: old ones, with new ones at places 4, 5 and 10.
* **ORRA-2556_MendedBlind_BladeOld**: Old blade in worn green paint, with a small brass plate for the cord. About X from 0 (shut) to -80 degrees (open, outer edge low).
* **ORRA-2556_MendedBlind_BladeNew**: New blade, thicker, unpainted, plain. About X from 0 (shut) to -80 degrees (open, outer edge low).
* **ORRA-2557_StrappedLedge**: Old stone trough that broke in two and was drawn together with two iron bands; one corbel is stone, the lost one was replaced by an iron bracket. For sills up to 1.1 m wide.
* **ORRA-2558_MixedGlassPanel**: Iron-framed roof glass, 1.00 x 2.00 m, mended many times: panes of different lengths, one of green glass, one replaced by a copper sheet, one cracked and held by a strip of lead. Lay it in the roof slope and pitch the actor.
* **ORRA-2559_CollaredGrille**: Eight upright bars with leaf points on three rails, screwed to the wall 55 mm in front of an opening of up to 1.00 x 1.30 m. Three broken bars are splinted with collars, one bar and one rail end were replaced in newer green iron.
* **ORRA-2560_RehungTransom_Frame**: Frame for 1.20 x 0.46 m over a door. The sash used to tip inwards from below and let the rain in; it was hung from the top instead: the old hinge places are filled, half of the sill was renewed.
* **ORRA-2560_RehungTransom_Sash**: Sash with a new lower rail; one pane is amber, one was replaced by a board with holes. Opens outwards at the foot: about X from 0 to -35 degrees; the iron stay on the room side is part of it.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperSheetSea | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_GlassAmber | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlassSeaGreen | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaintedTimber_Wisteria | 1.0 | 1024 px | 0.3 x 0.255 x 0.42, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Fresh | 2.0 | 2048 px | 1.3 x 1.14 x 0.92, everywhere |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 96 passed clean, 23 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1541_CourtDoor_LowerLeaf: pivot: origin is 0.028 m outside the bounds
* ORRA-1541_CourtDoor_UpperLeaf: pivot: origin is 0.012 m outside the bounds
* ORRA-1542_SlattedYardDoor_LeafLeft: pivot: origin is 0.012 m outside the bounds
* ORRA-1542_SlattedYardDoor_LeafRight: pivot: origin is 0.012 m outside the bounds
* ORRA-1543_TiledArchDoor_Leaf: pivot: origin is 0.016 m outside the bounds
* ORRA-1560_FretTransom_Frame: pivot: origin is 0.084 m outside the bounds
* ORRA-2041_StormDoor_Frame: texel_density: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies
* ORRA-2041_StormDoor_Leaf: pivot: origin is 0.028 m outside the bounds
* ORRA-2042_SeaGateDoors_Frame: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-2042_SeaGateDoors_LeafLeft: pivot: origin is 0.016 m outside the bounds
* ORRA-2042_SeaGateDoors_LeafRight: pivot: origin is 0.017 m outside the bounds
* ORRA-2042_SeaGateDoors_FloodBoard: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-2043_SprayArchDoor_Leaf: pivot: origin is 0.018 m outside the bounds
* ORRA-2045_ClinkerSlider_Leaf: pivot: origin is 0.020 m outside the bounds
* ORRA-2048_HauledShutter_Window: texel_density: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies
* ORRA-2048_HauledShutter_Window: duplicate_faces: 18 triangles duplicate another one in the same place
* ORRA-2048_HauledShutter_Leaf: texel_density: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies
* ORRA-2060_HoodedTransom_Frame: texel_density: M_BM_RopeFibre: 3.06x the density its 0.125 m tile implies
* ORRA-2541_PatchedPlankDoor_Leaf: pivot: origin is 0.028 m outside the bounds
* ORRA-2542_MendedWarehouseDoor_LeafLeft: pivot: origin is 0.016 m outside the bounds
* ORRA-2542_MendedWarehouseDoor_LeafRight: pivot: origin is 0.016 m outside the bounds
* ORRA-2543_RestoredArchDoor_Leaf: pivot: origin is 0.024 m outside the bounds
* ORRA-2545_HalfRebuiltSlider_Leaf: pivot: origin is 0.030 m outside the bounds
* ORRA-2555_SplintedShutterPair_Bar: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Moving parts

Ranges are free from 0 to the value given, in the opening named above.

| Part | Movement | Range (tested) |
|---|---|---|
| CourtDoor_LowerLeaf, _UpperLeaf (1541) | about Z, outwards; upper leaf first | 0 to -110, 0 to -125 degrees |
| SlattedYardDoor_LeafLeft, _LeafRight (1542) | about Z, outwards; left leaf first | 0 to -105, 0 to +105 |
| TiledArchDoor_Leaf (1543) | about Z, inwards | 0 to +100 |
| BenchHatch_Lid (1544), two pieces | about X | 0 to -62 |
| GlazedSlidingDoor_Leaf (1545), two pieces | along X | 0.97 m each |
| ServingWindow_Counter (1548) | about X | 0 (counter) to +88 (shut) |
| ServingWindow shutters (1548) | about Z | left 0 to -174, right 0 to +174 |
| FoldingShopWindow leaves (1549) | about Z; second leaf on the `fold` point of the first | first 0 to -90, second 0 to +180 |
| InwardCasement leaves (1553) | about Z, inwards | left 0 to +110, right 0 to -110 |
| PushOutLouver_Screen (1556) | about X, with two props | 0 to -35 |
| RoofLantern_Flap (1558) | about X | 0 to -50 |
| FretTransom_TurnPanel (1560) | about Z | 0 to 90 |
| StormDoor_Leaf (2041), SprayArchDoor_Leaf (2043) | about Z, outwards | 0 to -110, 0 to -95 |
| SeaGateDoors leaves (2042) | about Z, outwards; left leaf first, flood boards out | 0 to -108, 0 to +108 |
| BattenedHatch_Cover (2044), two pieces | lifts out | |
| ClinkerSlider_Leaf (2045), HalfRebuiltSlider_Leaf (2545) | along +X | 1.50 m, 2.15 m |
| HauledShutter_Leaf (2048) | along +Z | 1.01 m |
| StormBoardShop_Board (2049), three pieces | right end into the deeper slot, then 58 mm back to the left | |
| DeadlightWindow_Lid (2051) | about Z | 0 to -165 |
| StormCasement_StormSash (2053) | about X on its two hooks | 0 to -30, or lift off |
| CopperLouver_Blade (2056), six pieces | about X, all together | 0 (shut) to -75 (open) |
| HoodedTransom_Flap (2060) | about X, inwards | 0 to -25 |
| PatchedPlankDoor_Leaf (2541) | about Z, outwards | 0 to -110 |
| MendedWarehouseDoor leaves (2542) | about Z, outwards; left leaf first | 0 to -105, 0 to +105 |
| RestoredArchDoor_Leaf (2543) | about Z, inwards | 0 to +100 |
| ReboardedHatch leaves (2544) | pitched 7 degrees with the kerb, then about their own Y; left leaf first | 0 to -100, 0 to +100 |
| ResizedKitchenWindow leaves (2548), MendedCasement leaves (2553) | about Z, outwards; old leaf first | 0 to -95, 0 to +95 |
| MendedBlind blades (2556), fourteen pieces | about X | 0 (shut) to -80 (open) |
| RehungTransom_Sash (2560) | about X, outwards at the foot | 0 to -35 |

## Hanging the shutters

Hinge line: 5 mm outside the edge of the opening, 52 mm in front of the wall, leaf origin 16 mm above the sill, as in Batches 008 and 022. The leaves hang on `ORRA-0054_Shutter_Pintle` (Batch_008) or
`ORRA-0554_FoldShutter_WallPin` (Batch_022), two per leaf at the heights `pin_low` and `pin_high` of the manifest. Pins are not part of this batch. Angles: 1554 +-174, 1555 +-170, 2054 +-176, 2554 +-176,
2555 +-170 degrees lay the leaves on the wall. 2055 is meant to stay shut behind its bar.

## Glass

* Follow `UNREAL_IMPORT.md`, section 4c. Small panes use `M_BM_WindowGlass`, large clear ones `M_BM_PaneGlass`, coloured ones `M_BM_GlassSeaGreen` and `M_BM_GlassAmber`. With Nanite on, use the opaque
  dark version. Where the room behind is open to the player, use the see-through version and turn Nanite off for that mesh.
* The notes in the manifest say for which meshes the clear version is meant: the sliding door, folding window, roof glass, storm sash and similar.
* There is no room, curtain or display behind any window.

## Tests of the finished FBX files

`python fit_test.py` sets every frame into a wall opening of the named size and moves every part through its range against the finished files; it needs `bpy` and `tools/` beside this folder. Report:
`validation/fit_report.json`. `python loose_parts.py` lists parts that touch nothing (run it from the folder above).

* **Moving parts:** all ranges in the table above are free. SeaGateDoors can be turned a little further, to 118 degrees, but between 108 and 118 degrees the drip board grazes the guides of the flood boards at a few
  points.
* **Light:** straight rays through every closed set. What is left are single points at the corners of mouldings and the gaps left on purpose: the slats of 1542, the holes of 1555, the open pieces 1546, 2046
  and 2546, the blinds.
* **Orientation:** every surface of all 119 meshes faces outwards.
* **FBX check:** 119 files read back, 0 errors. Remaining warnings: 15 pivots lie up to 3 cm outside their mesh because they sit on the hinge or slide line, the origin of the frame of 1560 is the sill of the opening
  (8 cm below its lowest point), a rope coil in 2048 crosses itself, and 7 thin ropes use the rope texture at a finer scale than its tile size.
* **Set into the wall on purpose:** the rim tiles of 1541 and 1543 (up to 8 mm), the frames of 2052 and 2543 (under 1 mm against a stone surround), the sill stones of 2548 and the foot stones of 2552.
* **Loose parts:** what the script still names touches a wall, the paving or a moving part, which are not in its own mesh.

## Known weak points

* Nothing here has been seen in Unreal. Nanite, collision, glass and frame cost are untested there.
* The plants of 1547, 1557, 2057 and 2557 are part of their mesh and always the same.
* The heaviest meshes are the woven guard of 2052 (25,268 triangles), 1547 (18,830) and 1552 (18,778). All others stay under 15,000.
* 1548: hide or detach the chains when the counter is turned up; they are part of the counter mesh and do not fold.
* 1549: the second leaf hangs on the first, so the pair needs two linked turns.
* 1556, 2056 and 2556 need all blades or props to move together; no rig is included.
* 1546: the lamp in the niche is a model without a light source.
* 2044: the canvas is one stiff mesh. Hide it when the hatch is open.
* 2046 has no door leaf. The flood board in it is 0.26 m high: check the step height of the player.
* 2050 catches spray from one side only. Mirror the actor for the other side.
* The stairs under 1544, 2044 and 2544 are only started (0.84, 0.80 and 0.64 m). The cellar below is not modelled.
* The shapes of the carvings (leaf branch, rope, shell) are plain ornament. They carry no meaning in the story of Orra.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2045_ClinkerSlider_Leaf`: the grain of the overlapping boards now runs along each board; before, it ran across. Origin, size, connection points, collision and material names are unchanged.
