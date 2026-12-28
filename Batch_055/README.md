# Batch_055 - Settlement construction kit: sloping-site, coastal and repaired pieces

Catalog rows **ORRA-1721 to 1740** (variant V4, raised or sloped site), **ORRA-2221 to 2240** (variant V5, weathered by the coast) and **ORRA-2721 to 2740** (variant V6, repaired): 60 rows, 74 meshes. They extend the 2 m kit
`ORRA-0221` to `0240` (Batch_018) and its 1 m and 4 m sisters (Batch_034) and stand on the same grid.

No piece is a re-coloured or stretched copy of an earlier one. The first set answers "how does the kit get down a slope", the second "what does a wall look like that has stood in spray for eighty years, and what do people
build with there", the third "what was broken, and with what was it mended". The repairs are modelled: new timber beside the old, bricks in a stone wall, iron plates, butterfly keys.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Grid (same as Batch_018)
| What | Value |
|---|---|
| Grid in plan | 2.00 m; foundations, gates and work bays take 4.00 m |
| Storey, half storey | 3.00 m, 1.50 m |
| **Site step** | **0.50 m.** On a slope of 1 : 4 the ground falls by one site step per grid length. Fence, yard wall, garden stair, gate, stepped roof and ramps all use this step |
| Outer wall face | on the grid line, y = 0 of the piece; the body lies behind it (timber 0.16 m, stone 0.30 m) |
| Floors | walking surface at z = 0 |
| Roof pitch | 3 : 4. One grid length of depth climbs 1.50 m |
| Front | -Y (Unreal +Y). Right wall: turn by +90 degrees, back 180, left -90; in Unreal with the opposite sign |

## Which piece goes in place of what
| Row | Goes in place of | `17xx` sloping site | `22xx` coast | `27xx` repaired |
|---|---|---|---|---|
| `x1` floor | `FloorPanel_2m` | one post with four struts, extensions and foot stone | spaced deck, water runs through | three new boards, keys, a doubled joist |
| `x2` foundation | `FoundationTile_4m` | 2.50 m deep with a barrel vault | sea-worn blocks, weed, rings | three brick piers wedged under it |
| `x3` ramp | `FoundationRamp_2m` | trestle ramp, 4 m long, 1 m high | boat skids and a loose roller | iron wheel tracks |
| `x4` half wall | `HalfWall_2m` | stone base for falling ground | side of a boat | two old doors laid flat |
| `x5` full wall | `FullWall_2m` | stone below, boards above | silver shingles, storm laths | new feet and new lower boards |
| `x6` stone wall | `StoneWall_2m` | battered, 1.80 m below the floor; corner pier | beach cobbles and brick; brick pier | crack stitched with brick and tie rods |
| `x7` window | `WindowWall_2m` | band of three lights, does not open | tarred, with a storm flap | two old sashes, does not open |
| `x8` doorway | `DoorwayWall_2m` | steps and pent roof, with leaf | channels and four flood boards | closed cart door, with leaf |
| `x9` gable half | `GablePanel_2m` | starts 1.50 m higher | scales with half a round louvre | strapped rafter |
| `x0` cut corner | `AngledCorner_Wall` | bastion, 1.80 m below the floor | four facets on a curve, own floor | guard stone, plates |
| next `x1` eave | `EaveExtension_2m` | hollow-log gutter; cheek between stepped roofs | poles and stone weights | new tails, gutter in two parts |
| `x2` ridge | `RidgeJoint_2m` | stepped end | rope net with stones | copper wrapping |
| `x3` stair | `StairModule_2m` | garden stair, 0.50 m over 2 m (not a storey stair) | worn deck timber, rope for the hand | new front edges |
| `x4` balcony | `BalconyModule_2m` | footbridge to the hill and its bank seat | net loft with drying poles | green iron brackets |
| `x5` fence | `FenceSection_2m` | raked rails, falls 0.50 m; end post | driftwood stakes with a sand drift | hurdle in the gap |
| `x6` yard wall | `PerimeterWall_2m` | two steps of 0.25 m | sea wall with a nose | rebuilt breach |
| `x7` gate | `SettlementGate_4m` | iron hoop over three steps | ship's ribs | stone pier for a lost post |
| `x8` work bay | `WorkspaceBay_4m` | deck on legs, 4 x 3 m | sail on four spars, 4 x 3 m | cast post, tie rods, iron sheets |
| `x9` lean-to | `LeanToStore_2m` | two tiers, needs ground 1.50 m lower | front half of a boat | old sashes, potting shed |
| `x0` lookout | `LookoutDeck_2m` | hangs out from the slope | ship's mast | spliced legs |

The first ten lines are rows 21 to 30, the second ten rows 31 to 40 of each hundred: `1721` floor, `1731` eave.

## Moving and loose parts
| Fixed mesh | Loose mesh | Seat (x, y, z in metres, Blender) | Movement |
|---|---|---|---|
| `DoorwayWall_HillSteps_2m` | `DoorwayWall_HillLeaf` | 0.452, 0.062, 0.006 | about Z, 0 to 100 degrees, inwards |
| `LeanToStore_TwoTier_2m` | `LeanToStore_TierLeaf` | 0.152, -1.360, 0.02; second one mirrored at x = 1.848 | about Z, 0 to -150 degrees, outwards |
| `WindowWall_StormShutter_2m` | `WindowWall_StormFlap` | 1, -0.052, 2.262 | about X, 0 to -105 degrees, upwards |
| `DoorwayWall_FloodBoard_2m` | `DoorwayWall_FloodBoards` | 1, 0, 0 | lifted out along Z |
| `DoorwayWall_ClosedCartDoor_2m` | `DoorwayWall_PatchedLeaf` | 0.452, 0.062, 0.006 | about Z, 0 to -100 degrees outwards, 0 to 90 inwards |
| `FoundationRamp_BoatSkids_2m` | `FoundationRamp_SkidRoller` | 1, -1.0, -0.25 | rolls about X |

In Unreal the y value changes its sign, and so does the direction of a turn about Z.

## Building with it
* **A house on a slope** (`previews/_assembly_hillhouse.png`): `FoundationTile_HillVault_4m` under the downhill half, `StoneWall_Battered_2m` with `StoneWall_BatteredPier` at the front, `FullWall_HillSide_2m` or `WindowWall_HighBand_2m` at the back.
  `BalconyModule_HillBridge_2m` leaves the upper floor towards the hill; set `BalconyModule_HillAbutment` at its outer end.
* **A row that climbs** (`previews/_assembly_steprow.png`): set every next house 0.50 m higher; `RoofPanel_StepCheek` and `RidgeJoint_StepEnd_2m` close the gap between the roofs. Mirror the cheek when the lower house is on the left.
* **Fences and yard walls on a slope:** place each following module 0.50 m lower. Both fall towards +X; mirror them (scale X = -1) for ground that rises to the right.
* **Posts of different length:** under `FloorPanel_PoleFoot_2m` put `FloorPanel_PoleStone` at -1.50 m, or first one or more `FloorPanel_PoleExtension`.
* **Halves:** `GablePanel_*` are left halves. The right half is the same mesh mirrored; Unreal turns the faces round by itself when a scale is negative.
* **A sail that moves:** `WorkspaceBay_SailRoof_4m` is static. For wind use World Position Offset in the material of the sail section only (a sine of 1 to 2 cm, 0.3 Hz, faded to zero at the four corners by the distance to the spars), otherwise the ropes
  tear off the cloth.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1721_FloorPanel_PoleFoot_2m | primary | 2 x 2 x 1.5 | 2 x 2 x 3 | 7,454 | 3 | corner of the panel, walking surface |
| ORRA-1721_FloorPanel_PoleExtension | companion | 0.44 x 0.44 x 1.5 | 0 x 0 x 1.5 | 1,744 | 1 | middle of the post, upper end |
| ORRA-1721_FloorPanel_PoleStone | companion | 1.04 x 1 x 0.72 | one-off | 3,116 | 2 | upper face, middle |
| ORRA-1722_FoundationTile_HillVault_4m | primary | 4.05 x 4.05 x 2.51 | 4 x 4 x 3 | 49,576 | 9 | corner of the tile, walking surface |
| ORRA-1723_FoundationRamp_Trestle_4m | primary | 1.98 x 4.07 x 2.35 | 2 x 4 x 1 | 13,986 | 7 | left end of the upper edge, level with the floor it leads to |
| ORRA-1724_HalfWall_SlopeBase_2m | primary | 2 x 0.35 x 2.46 | 2 x 0 x 1.5 | 12,763 | 2 | outer wall face on the grid line, left end, floor level |
| ORRA-1725_FullWall_HillSide_2m | primary | 2.01 x 0.37 x 3.62 | 2 x 0 x 3 | 17,124 | 2 | outer wall face on the grid line, left end, floor level |
| ORRA-1726_StoneWall_Battered_2m | primary | 2.01 x 0.83 x 4.8 | 2 x 0 x 3 | 22,552 | 2 | outer wall face on the grid line, left end, floor level |
| ORRA-1726_StoneWall_BatteredPier | companion | 0.91 x 0.91 x 4.8 | one-off | 3,588 | 2 | grid point, floor level |
| ORRA-1727_WindowWall_HighBand_2m | primary | 2.01 x 0.5 x 3.62 | 2 x 0 x 3 | 15,718 | 2 | outer wall face on the grid line, left end, floor level |
| ORRA-1728_DoorwayWall_HillSteps_2m | primary | 2 x 1.78 x 4 | 2 x 0 x 3 | 12,794 | 7 | outer wall face on the grid line, left end, floor level |
| ORRA-1728_DoorwayWall_HillLeaf | companion | 1.1 x 0.12 x 2.21 | one-off | 3,148 | 1 | hinge line on the left, lower edge; the leaf runs along +X when closed |
| ORRA-1729_GablePanel_RaisedHeel_2m | primary | 2 x 0.17 x 3 | 2 x 0 x 3 | 2,334 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-1730_AngledCorner_Bastion | primary | 2.58 x 2.58 x 4.8 | 2 x 2 x 3 | 20,430 | 2 | grid point of the outer corner that is cut off, floor level |
| ORRA-1731_EaveExtension_LogGutter_2m | primary | 2.1 x 1.07 x 1.15 | 2 x 0 x 0 | 3,162 | 2 | outer edge of the wall head, left end |
| ORRA-1731_RoofPanel_StepCheek | companion | 0.08 x 2.52 x 2.36 | 0 x 2 x 1.5 | 852 | 1 | outer edge of the wall head of the higher roof, on the grid line between the two houses |
| ORRA-1732_RidgeJoint_StepEnd_2m | primary | 2.14 x 0.92 x 1.07 | 2 x 0 x 0 | 1,992 | 2 | ridge line where the undersides of both roof planes meet |
| ORRA-1733_StairModule_Terrace_2m | primary | 2 x 2.04 x 1.05 | 2 x 2 x 0.5 | 15,924 | 3 | left end of the foot, lower level |
| ORRA-1734_BalconyModule_HillBridge_2m | primary | 1.96 x 2 x 1.43 | 2 x 2 x 0 | 6,880 | 3 | wall face at the left grid point, walking surface level with the floor behind |
| ORRA-1734_BalconyModule_HillAbutment | companion | 2.77 x 0.8 x 1.46 | one-off | 4,548 | 2 | outer end of the last bridge module, left grid point, walking surface |
| ORRA-1735_FenceSection_RakedRails_2m | primary | 2.14 x 0.14 x 1.9 | 2 x 0 x 0.5 | 858 | 1 | middle of the first post, ground level |
| ORRA-1735_FenceSection_RakedEndPost | companion | 0.16 x 0.88 x 1.9 | one-off | 404 | 1 | middle of the post, ground level |
| ORRA-1736_PerimeterWall_Stepped_2m | primary | 2.01 x 0.54 x 2.17 | 2 x 0 x 0.5 | 13,368 | 2 | middle of the wall on the ground line, left end |
| ORRA-1737_SettlementGate_HoopOnSteps_4m | primary | 4.01 x 1.37 x 4.57 | 4 x 0 x 0.5 | 12,792 | 15 | ground level in front, left grid point of the opening |
| ORRA-1738_WorkspaceBay_StiltDeck_4m | primary | 4.46 x 3.84 x 5.08 | 4 x 3 x 0 | 32,162 | 18 | front left corner of the plan, walking surface |
| ORRA-1739_LeanToStore_TwoTier_2m | primary | 2.01 x 1.86 x 4.62 | 2 x 0 x 0 | 11,256 | 9 | wall face at the grid point, level of the house floor |
| ORRA-1739_LeanToStore_TierLeaf | companion | 0.85 x 0.06 x 1.79 | one-off | 2,228 | 1 | hinge line on the left, lower edge; the leaf runs along +X when closed |
| ORRA-1740_LookoutDeck_HillCantilever | primary | 2.21 x 3.32 x 5.28 | 2 x 2 x 0 | 14,912 | 10 | front left corner of the deck, walking surface; the hill is on +Y |
| ORRA-2221_FloorPanel_SpacedDeck_2m | primary | 1.99 x 1.98 x 0.19 | 2 x 2 x 3 | 12,562 | 1 | corner of the panel, walking surface |
| ORRA-2222_FoundationTile_SeaPlinth_4m | primary | 4.11 x 4.11 x 1.01 | 4 x 4 x 3 | 75,952 | 1 | corner of the tile, walking surface |
| ORRA-2223_FoundationRamp_BoatSkids_2m | primary | 2.08 x 2.01 x 0.7 | 2 x 2 x 0.5 | 22,344 | 3 | left end of the upper edge, level with the floor it leads to |
| ORRA-2223_FoundationRamp_SkidRoller | companion | 1.6 x 0.1 x 0.1 | one-off | 576 | 1 | middle of the roller, on the line of the ramp (0.03 m below the top of the skids) |
| ORRA-2224_HalfWall_BoatPlank_2m | primary | 2 x 0.24 x 1.5 | 2 x 0 x 1.5 | 5,922 | 2 | outer wall face on the grid line, left end, floor level |
| ORRA-2225_FullWall_SilverShingle_2m | primary | 2 x 0.21 x 3 | 2 x 0 x 3 | 5,482 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-2226_StoneWall_SeaCobble_2m | primary | 2 x 0.3 x 3 | 2 x 0 x 3 | 45,600 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-2226_StoneWall_SeaCobblePier | companion | 0.35 x 0.35 x 2.99 | one-off | 6,876 | 1 | grid point, floor level |
| ORRA-2227_WindowWall_StormShutter_2m | primary | 2 x 0.27 x 3 | 2 x 0 x 3 | 9,108 | 4 | outer wall face on the grid line, left end, floor level |
| ORRA-2227_WindowWall_StormFlap | companion | 1.15 x 0.09 x 1.38 | one-off | 2,526 | 1 | middle of the hinge line at the upper edge; the leaf hangs down |
| ORRA-2228_DoorwayWall_FloodBoard_2m | primary | 2 x 0.57 x 3.31 | 2 x 0 x 3 | 5,488 | 4 | outer wall face on the grid line, left end, floor level |
| ORRA-2228_DoorwayWall_FloodBoards | companion | 1.18 x 0.09 x 0.87 | one-off | 1,288 | 1 | middle of the doorway, floor level, outer wall face |
| ORRA-2229_GablePanel_LouvreEye_2m | primary | 2.12 x 0.19 x 1.63 | 2 x 0 x 1.5 | 3,666 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-2230_AngledCorner_WindFacets | primary | 2.16 x 2.16 x 3 | 2 x 2 x 3 | 10,136 | 8 | grid point of the outer corner that is cut off, floor level |
| ORRA-2230_AngledCorner_WindFloor | companion | 2 x 2 x 0.19 | 2 x 2 x 3 | 1,254 | 1 | grid point of the cut-off corner, walking surface |
| ORRA-2231_EaveExtension_StoneWeights_2m | primary | 2.1 x 0.99 x 1.11 | 2 x 0 x 0 | 8,190 | 6 | outer edge of the wall head, left end |
| ORRA-2232_RidgeJoint_RopeNet_2m | primary | 2 x 1.14 x 0.54 | 2 x 0 x 0 | 7,574 | 1 | ridge line where the undersides of both roof planes meet |
| ORRA-2233_StairModule_RopeRail | primary | 1.1 x 2.03 x 2.53 | 1 x 2 x 1.5 | 6,996 | 10 | left end of the foot, lower floor |
| ORRA-2234_BalconyModule_NetLoft_2m | primary | 2.04 x 1.68 x 3.68 | 2 x 0 x 3 | 22,322 | 6 | wall face at the grid point, walking surface level with the floor behind |
| ORRA-2235_FenceSection_SandFence_2m | primary | 2.01 x 2.1 x 1.85 | 2 x 0 x 1.5 | 12,964 | 2 | ground line of the stakes, left end |
| ORRA-2236_PerimeterWall_SeaWall_2m | primary | 2.01 x 0.82 x 2.32 | 2 x 0 x 0 | 28,172 | 2 | ground line on the land side of the wall axis, left end |
| ORRA-2237_SettlementGate_ShipRibs_4m | primary | 4.3 x 1.38 x 4.61 | 4 x 0 x 0 | 8,292 | 19 | ground level, left grid point of the opening |
| ORRA-2238_WorkspaceBay_SailRoof_4m | primary | 4.45 x 4.03 x 3.81 | 4 x 3 x 0 | 37,968 | 10 | front left corner of the plan, ground level |
| ORRA-2239_LeanToStore_HalfBoat_2m | primary | 1.6 x 0.8 x 2.76 | 2 x 0 x 0 | 14,402 | 5 | wall face at the grid point, ground level |
| ORRA-2240_LookoutDeck_MastTop | primary | 3.47 x 3.29 x 6.05 | 2 x 2 x 3 | 19,396 | 12 | front left corner of the grid square, ground level |
| ORRA-2721_FloorPanel_Patched_2m | primary | 2 x 2 x 0.2 | 2 x 2 x 3 | 10,414 | 1 | corner of the panel, walking surface |
| ORRA-2722_FoundationTile_Underpinned_4m | primary | 4.01 x 4.04 x 1.01 | 4 x 4 x 3 | 27,194 | 1 | corner of the tile, walking surface |
| ORRA-2723_FoundationRamp_IronTracks_2m | primary | 1.97 x 2.01 x 0.73 | 2 x 2 x 0.5 | 9,944 | 3 | left end of the upper edge, level with the floor it leads to |
| ORRA-2724_HalfWall_OldDoors_2m | primary | 2 x 0.24 x 1.5 | 2 x 0 x 1.5 | 4,202 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-2725_FullWall_ScarfedFeet_2m | primary | 2 x 0.22 x 3 | 2 x 0 x 3 | 11,914 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-2726_StoneWall_BrickRepair_2m | primary | 2.01 x 0.45 x 3 | 2 x 0 x 3 | 27,652 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-2727_WindowWall_TwoSashes_2m | primary | 2 x 0.19 x 3 | 2 x 0 x 3 | 7,100 | 9 | outer wall face on the grid line, left end, floor level |
| ORRA-2728_DoorwayWall_ClosedCartDoor_2m | primary | 2.01 x 0.37 x 3.13 | 2 x 0 x 3 | 8,514 | 4 | outer wall face on the grid line, left end, floor level |
| ORRA-2728_DoorwayWall_PatchedLeaf | companion | 1.1 x 0.1 x 2.21 | one-off | 3,148 | 1 | hinge line on the left, lower edge; the leaf runs along +X when closed |
| ORRA-2729_GablePanel_StrappedRafter_2m | primary | 2.03 x 0.26 x 1.57 | 2 x 0 x 1.5 | 2,439 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-2730_AngledCorner_GuardStone | primary | 2.23 x 2.23 x 3.36 | 2 x 2 x 3 | 18,700 | 2 | grid point of the outer corner that is cut off, floor level |
| ORRA-2731_EaveExtension_SplicedTails_2m | primary | 2.1 x 1.18 x 1.11 | 2 x 0 x 0 | 5,374 | 2 | outer edge of the wall head, left end |
| ORRA-2732_RidgeJoint_CopperWrap_2m | primary | 2 x 0.7 x 0.55 | 2 x 0 x 0 | 7,478 | 1 | ridge line where the undersides of both roof planes meet |
| ORRA-2733_StairModule_NewNosings | primary | 1.03 x 2.03 x 1.8 | 1 x 2 x 1.5 | 3,407 | 1 | left end of the foot, lower floor |
| ORRA-2734_BalconyModule_IronBrackets_2m | primary | 2 x 1.67 x 2.15 | 2 x 0 x 3 | 8,748 | 4 | wall face at the grid point, walking surface level with the floor behind |
| ORRA-2735_FenceSection_Mended_2m | primary | 2.18 x 0.25 x 2.16 | 2 x 0 x 0 | 16,100 | 1 | middle of the first post, ground level |
| ORRA-2736_PerimeterWall_Rebuilt_2m | primary | 2.01 x 0.47 x 1.82 | 2 x 0 x 0 | 14,188 | 1 | middle of the wall on the ground line, left end |
| ORRA-2737_SettlementGate_StonePier_4m | primary | 4.91 x 2.07 x 4.3 | 4 x 0 x 0 | 17,409 | 5 | ground level, left grid point of the opening |
| ORRA-2738_WorkspaceBay_PatchedRoof_4m | primary | 4.13 x 3.9 x 4.05 | 4 x 0 x 0 | 30,114 | 8 | ground level, front left corner of the plan |
| ORRA-2739_LeanToStore_OldSashes_2m | primary | 2 x 1.84 x 3.02 | 2 x 0 x 0 | 14,581 | 7 | wall face at the grid point, ground level |
| ORRA-2740_LookoutDeck_SplicedLegs | primary | 2.2 x 2.2 x 4.5 | 2 x 2 x 3 | 15,202 | 10 | ground level, front left corner of the plan |

### Notes per asset

* **ORRA-1721_FloorPanel_PoleFoot_2m**: Floor panel 2 x 2 m on a single post with four raking struts, for houses that stand clear of a slope. Each panel has its own foot, so neighbours may stand on ground of different height: put FloorPanel_PoleStone under the post at -1.50 m, or first one or more FloorPanel_PoleExtension of 1.50 m each. Free height under the edge beams 1.23 m, with one extension 2.73 m.
* **ORRA-1721_FloorPanel_PoleExtension**: Lengthens the post of FloorPanel_PoleFoot by 1.50 m, half a storey. Iron shoes at both ends, four eyes at mid height for tie rods.
* **ORRA-1721_FloorPanel_PoleStone**: Foundation stone for one post, wedged with field stones. Stands about 0.24 m out of the ground, reaches 0.70 m down.
* **ORRA-1722_FoundationTile_HillVault_4m**: Plinth 4 x 4 m for a site that falls towards the front: 2.50 m deep, so the downhill side may show up to 2.0 m. A barrel vault of 1.50 m width, 1.77 m height and 2.10 m depth opens there as a store or boat cellar; it is lower than the player, so treat it as something to look into. Kerb with a drip edge of 2 cm; paving, height and joints as in FoundationTile_4m. All four sides are faced.
* **ORRA-1723_FoundationRamp_Trestle_4m**: Ramp on three trestles: 4.00 m long, 1.00 m high, slope 1 : 4 like FoundationRamp_2m, which continues it at the foot when the floor lies 1.50 m above the ground. Grip battens, guard 1.03 m high on both sides, 1.79 m clear between the rails.
* **ORRA-1724_HalfWall_SlopeBase_2m**: Half storey for a slope: a stone base that goes 0.95 m below the floor, there as a plinth 8 mm in front of the wall, takes up the fall of the ground, so the wall head stays level while the ground beside it drops by up to 0.80 m. Above it boards with 18 mm of air between them, for a store that has to stay dry. Same cap and height as HalfWall_2m.
* **ORRA-1725_FullWall_HillSide_2m**: Full storey for the uphill side of a house: stone up to 1.12 m, where the ground may stand against the wall, with two weep slots of 6 cm and a projecting drip course; weatherboards above, a louvred vent of 0.74 x 0.50 m under the wall head. The stone goes 0.62 m below the floor, there as a plinth 8 mm in front of the wall. Timber part 0.16 m thick on the grid line like FullWall_2m, stone part 0.30 m like StoneWall_2m.
* **ORRA-1726_StoneWall_Battered_2m**: Stone storey for the downhill side: below the floor the wall goes on for 1.80 m, thicker and with a sloping face that stands 0.30 m out at 1.50 m depth. String course at floor level, a drain with a spout stone at -0.55 m for the space under the floor. Above the floor it is as thick as StoneWall_2m and takes the same plates, floors and roofs.
* **ORRA-1726_StoneWall_BatteredPier**: Corner of the battered stone wall: pier 0.35 m square above the floor, spreading on both outer sides below it. As built for walls along +x and +y; turn it in steps of 90 degrees for the other corners.
* **ORRA-1727_WindowWall_HighBand_2m**: Window wall for a room that lies half in the ground: stone up to 1.55 m and, as a plinth 8 mm in front of the wall, 0.62 m below the floor, above it a band of three glazed lights, each 0.49 x 0.90 m, between oak posts. Placed next to each other the panels make one long band. The lights do not open; the glass is a slot of its own.
* **ORRA-1728_DoorwayWall_HillSteps_2m**: Door for a floor that lies 0.50 m above the ground: stone platform and steps of 17 cm in front of the wall, an iron hand rail on the left and a small pent roof on curved brackets. Doorway 1.12 x 2.24 m as in DoorwayWall_2m: it takes DoorwayWall_HillLeaf or the frame and leaf of ORRA-0041. Ends on the grid on both sides; the steps reach 1.60 m out.
* **ORRA-1728_DoorwayWall_HillLeaf**: Boarded leaf in deep green with a small light at eye height, 1.09 x 2.21 m. Opens inwards: turn it by 0 to 100 degrees (Blender angle, positive is inwards; in Unreal the sign is reversed).
* **ORRA-1729_GablePanel_RaisedHeel_2m**: Left half of a gable that starts half a storey above the wall head, for the uphill half of a house or an attic one can stand in: 1.50 m high at the eave, 3.00 m at the ridge, slope 3 : 4. It replaces a HalfWall with a GablePanel on top. Exposed frame with plaster on both sides and a vent with a round head. Mirror it (scale X = -1) for the right half.
* **ORRA-1730_AngledCorner_Bastion**: Diagonal wall over one grid square for the downhill corner of a house: a stone bastion that goes 1.80 m below the floor and leans inwards as it rises, weatherboards above with two narrow lights. Meets the same walls as AngledCorner_Wall; floor of the cut square: AngledCorner_Floor.
* **ORRA-1731_EaveExtension_LogGutter_2m**: Eave with a gutter made of a hollowed log, 0.20 m wide, on crooked arms: on a slope it keeps the roof water away from the uphill wall. Overhang and roof line as in EaveExtension_2m; arms and posts reach 0.84 m down the wall. The gutter is level: let it run out into a RainChain or a barrel at the end of the row.
* **ORRA-1731_RoofPanel_StepCheek**: Closes the side of a roof where the next house of the row stands one site step (0.50 m) lower: upright boards, cap and lead soakers, 0.44 m high. As built the lower roof is on the right; mirror it (scale X = -1) for a lower roof on the left. Covers the eave and one RoofPanel_2m; the shakes of both roofs run against it.
* **ORRA-1732_RidgeJoint_StepEnd_2m**: Last ridge piece of a house whose neighbour in the row stands one site step (0.50 m) lower: cap of lapped stone slabs, boarded end with a turned knob over the lower ridge. The other end joins RidgeJoint_2m. Below the boards RoofPanel_StepCheek closes the slope on both sides. Turn it by 180 degrees when the lower house is on the left.
* **ORRA-1733_StairModule_Terrace_2m**: Garden stair for the site slope 1 : 4: three broad steps of 16.7 cm rise and 66.7 cm going climb one site step of 0.50 m over one grid length. Riser stones, treads of small basalt setts between edge stones. Repeats up the hill and sideways. The last tread is level with the foot of the next module, with FoundationTile_4m or a floor.
* **ORRA-1734_BalconyModule_HillBridge_2m**: Footbridge, 2.00 m long and 1.79 m clear between lattice railings, from the door of an upper floor to the hill behind the house. Two logs carry the deck; modules follow each other every 2 m, up to two between supports. The far end rests on BalconyModule_HillAbutment or on another wall.
* **ORRA-1734_BalconyModule_HillAbutment**: Bank seat for the far end of BalconyModule_HillBridge: the bridge logs lie on two slabs behind the face, a threshold stone meets the path. Stands in the slope; the face reaches 1.45 m below the path. Place its pivot at the outer end of the last bridge module (2.00 m in front of the pivot of that module): the last 0.36 m of the logs then rest on the slabs.
* **ORRA-1735_FenceSection_RakedRails_2m**: Post-and-rail fence of cleft oak for sloping ground: four rails and a brace, 1.30 m high, falling one site step (0.50 m) per grid length. The rails run into the next post; end a run with FenceSection_RakedEndPost. Mirror it (scale X = -1) for ground that rises to the right. Each following module is placed 0.50 m lower.
* **ORRA-1735_FenceSection_RakedEndPost**: Last post of a raked fence, held by a raking strut that goes into the ground 0.7 m behind it. Turn it so that the strut stands uphill.
* **ORRA-1736_PerimeterWall_Stepped_2m**: Yard wall for the site slope: two level lengths of 1.00 m, each 0.25 m lower than the one before, 1.29 m high above the upper ground line. Mortared field stone, coping of paired slabs under a round ridge stone. Goes 0.62 m into the ground, so the ground beside it may be sloped or stepped. Place each following module 0.50 m lower; mirror it for a slope that rises to the right. Piers: PerimeterWall_EndPier.
* **ORRA-1737_SettlementGate_HoopOnSteps_4m**: Open gate where a path climbs one site step: two stone piers 1.56 m high, three steps of 16.7 cm between them and a double hoop of green iron with rings, with a ring for a lantern in the middle. Clear way 2.82 m wide; headroom above the top step 2.4 m in the middle and at least 1.9 m over the middle 2 m. Takes two grid lengths in a run of yard wall; the piers reach the grid lines on both sides. A fence ends at the pier without an end post. The steps run from -0.50 to 0.50 m, the piers stand 0.12 m further out in front and behind.
* **ORRA-1738_WorkspaceBay_StiltDeck_4m**: Roofed work deck of 4 x 3 m for a slope that falls by 1.00 m towards the front: six legs on stones, the front ones 1.5 m high, a boarded lean roof that rises to the back, bench 2.50 m long at the railing, two stools, peg rail. The way in is on the right side and at the back right. Free height 2.1 m at the front plate, 2.7 m behind. For a different fall sink the leg stones deeper.
* **ORRA-1739_LeanToStore_TwoTier_2m**: Store against the wall of a raised house: a dry cupboard at floor level with three shelves, below it a rack for split logs, 0.95 m high, on the ground 1.50 m lower. Close the cupboard with two LeanToStore_TierLeaf, the second one mirrored. Same width, depth and roof line as LeanToStore_2m, but it needs the ground 1.5 m below the floor.
* **ORRA-1739_LeanToStore_TierLeaf**: Louvred leaf of the upper cupboard, 0.84 x 1.79 m. Opens outwards by 0 to -150 degrees (Blender angle; positive in Unreal). Mirror it (scale X = -1) at x = 1.848 for the right leaf.
* **ORRA-1740_LookoutDeck_HillCantilever**: Lookout that hangs out from a steep slope: deck of 2.0 x 2.1 m, level with the path behind it, on two beams held down by an anchor of stone; two struts go down to footings 2.5 m below. Railing 1.06 m on three sides, a bench, a taller corner post with a lantern hook. Needs ground that falls by about 2.5 m within 2 m, or a cliff edge.
* **ORRA-2221_FloorPanel_SpacedDeck_2m**: Open deck for places where spray comes over: silvered boards 12 cm wide with 16 mm of air between them, joists under strips of lead, rusty nail heads. Water and sand fall through. Same size, thickness and edge beams as FloorPanel_2m; as an upper floor it lets light and rain through.
* **ORRA-2222_FoundationTile_SeaPlinth_4m**: Plinth for the water's edge: large blocks with edges rounded by the sea and washed-out joints, weed and barnacles on the lowest course, a shallow gutter in the paving that leads to the front, two mooring rings at the front. Size, height and joints of FoundationTile_4m; the kerb is level all round, so walls stand on it as usual. The weed line lies 0.65 m below the floor.
* **ORRA-2223_FoundationRamp_BoatSkids_2m**: Ramp for hauling a rowing boat up to a boat house floor: two worn skids 1.16 m apart, a foot path with battens between them, beach stones beside them, wet and grown over at the foot. Length, height and slope of FoundationRamp_2m. FoundationRamp_SkidRoller lies loose across the skids.
* **ORRA-2223_FoundationRamp_SkidRoller**: Loose wooden roller, 1.60 m long and 0.10 m thick, for hauling a boat over the skids. Turns round X.
* **ORRA-2224_HalfWall_BoatPlank_2m**: Half storey made from the side of an old boat: seven lapped strakes with copper rivets on ribs, still in the boat's colours, a rope fender under the cap. The planking bellies out by up to 4 cm in front of the grid line and ends on the line at the bottom and the top. Height, cap and ends of HalfWall_2m.
* **ORRA-2225_FullWall_SilverShingle_2m**: Full storey clad with split shingles that the salt has turned silver; the lowest four courses are tarred. Two storm laths, bolted through to the frame, hold the cladding in a gale; a few shingles have gone and show the boards. Frame, size and ends of FullWall_2m.
* **ORRA-2226_StoneWall_SeaCobble_2m**: Full storey of round cobbles from the beach, light and dark, bedded in mortar between lacing courses of brick, 0.30 m thick, both faces alike. Wall plates, floor and roof connections of StoneWall_2m. Cobbles cannot make a corner: close it with StoneWall_SeaCobblePier.
* **ORRA-2226_StoneWall_SeaCobblePier**: Brick pier 0.35 m square for corners, T joints and free ends of the cobble wall.
* **ORRA-2227_WindowWall_StormShutter_2m**: Full storey in tarred weatherboards with the standard window opening of 1.00 x 1.30 m, sill 0.90 m: it takes the frames ORRA-0053, 0056 and 0079. Limewashed casing, stone sill, lead over the head. WindowWall_StormFlap hangs from the head of the casing and closes the opening in a gale.
* **ORRA-2227_WindowWall_StormFlap**: Storm flap, 1.15 x 1.36 m, hinged at its upper edge. Closed at 0 degrees; it opens upwards and outwards round X by 0 to -105 degrees (Blender angle: the lower edge moves towards -Y) and is held by two iron props, which are modelled folded up.
* **ORRA-2228_DoorwayWall_FloodBoard_2m**: Doorway of 1.12 x 2.24 m for a quay that floods at spring tides: tarred boards up to 1.2 m, silver shingles above, a stone threshold 1.5 cm below the floor and iron channels on both jambs that take DoorwayWall_FloodBoards. Lead-covered hood. Takes the frame and leaf of ORRA-0041 or DoorwayWall_HillLeaf behind the channels.
* **ORRA-2228_DoorwayWall_FloodBoards**: Four flood boards, 0.87 m high together, that slide into the iron channels of DoorwayWall_FloodBoard_2m. Lift them out one by one for normal days.
* **ORRA-2229_GablePanel_LouvreEye_2m**: Left half of a gable in silvered fish-scale shingles, with one half of a round louvred eye of 0.72 m at the ridge. Two halves, the second mirrored (scale X = -1), make the whole eye. Size, slope and foot of GablePanel_2m; the lowest course hangs 5 cm over the wall below.
* **ORRA-2230_AngledCorner_WindFacets**: Corner without an edge for the wind to pull at: four facets on a quarter circle of 2.00 m radius over one grid square, stone foot 0.46 m high, tarred shingles above it, then silvered ones. Meets the same walls as AngledCorner_Wall; it gives more floor than the straight cut, so use its own floor, AngledCorner_WindFloor.
* **ORRA-2230_AngledCorner_WindFloor**: Floor of the square behind AngledCorner_WindFacets, rounded like the wall. Also serves as the ceiling and as the floor above.
* **ORRA-2231_EaveExtension_StoneWeights_2m**: Eave for a windy shore: two poles lie across the shakes, held down by ropes with beach stones that hang below the eave. Overhang and roof line as in EaveExtension_2m. The stones reach 0.93 m below the wall head, 0.6 m in front of the wall: keep doors and shutters clear of them or use the plain eave there. The ropes end at the upper edge of the piece.
* **ORRA-2232_RidgeJoint_RopeNet_2m**: Ridge for an exposed roof: tarred cap boards under a net of ropes that is weighted with stones on both slopes. Beam, joints and cap line of RidgeJoint_2m; ropes and stones reach 0.6 m down the shakes on both sides. The two cross ropes run on into the next module.
* **ORRA-2233_StairModule_RopeRail**: Flight in old deck timber: nine treads of 16.7 cm rise, hollowed in the middle by many feet, between plank strings, with a rope for the hand on the left side (hand height 1.0 m, rope sags 5 cm). Length, width and connections of StairModule_2m; the right side takes StairModule_Rail. The collision steps are flat and lie 4 mm under the edges of the treads.
* **ORRA-2234_BalconyModule_NetLoft_2m**: Balcony of a net loft: open deck, rails of thin spars lashed to the posts, two drying poles 2.1 and 2.3 m above the deck with a net and three floats. Size, height and joints of BalconyModule_2m; close the ends with BalconyModule_EndRail. The net has no collision; it takes up the middle of the balcony, so leave it out of rows where people must pass (delete the rope material part in a copy).
* **ORRA-2235_FenceSection_SandFence_2m**: Fence that catches blown sand: driftwood stakes 0.8 to 1.4 m high, tied with two twisted ropes, and the low drift that has gathered on the lee side (+Y). Stakes, ropes and drift run on into the next module; the drift fades into the ground 0.6 to 0.9 m from the fence. The drift uses a pale shell gravel: exchange that material for the beach material of the map where the fence stands.
* **ORRA-2236_PerimeterWall_SeaWall_2m**: Sea wall for the edge of a settlement: battered face of large blocks towards the water (-Y), coping with a nose that throws the spray back, weep pipe, mooring ring, weed and barnacles on the lower courses. 1.40 m high above the ground on the land side, faced down to 0.90 m below it on the water side. Stands in line with PerimeterWall_2m; PerimeterWall_EndPier closes its ends. For the harbour datum put the ground line at z = 0: the wall then dries out just below high water (-0.90 m).
* **ORRA-2237_SettlementGate_ShipRibs_4m**: Open gate from the ribs of an old ship: two pairs of curved timbers with their treenails and stubs of planking, lashed together over a piece of keel, on stone feet. 3.8 m high, clear way 3.0 m wide at hip height, headroom 3.4 m in the middle and at least 2.2 m over the middle 2.3 m. Takes two grid lengths; its feet stand 17 cm inside the grid lines, so end the yard wall or fence on both sides with its own pier or end post. Ring for a lantern.
* **ORRA-2238_WorkspaceBay_SailRoof_4m**: Place for mending nets, 4 x 3 m, under an old sail that is stretched between four spars at different heights so that rain runs off the front left corner. A net hangs over a pole on two crutches; bench of a plank on casks, floats, coiled rope. Stays and pegs stand up to 0.7 m outside the plan. Lowest edge of the sail 2.1 m, highest 3.0 m. The sail is one closed sheet of 4 mm; for movement use a small vertex wind (see README).
* **ORRA-2239_LeanToStore_HalfBoat_2m**: Store made of the front half of a clinker rowing boat, stood on its cut end against a wall: lapped planking, keel fixed to the wall with iron plates, floor and three shelves cut to the shape of the hull, blank name board. The bow leans out over the opening and keeps the rain off. 1.6 m wide, 0.8 m deep, 2.5 m high; it takes one grid length and the height of LeanToStore_2m. The collision is solid: for a store the player can reach into, use the mesh as complex collision.
* **ORRA-2240_LookoutDeck_MastTop**: Lookout on an old ship's mast: deck of 1.9 x 1.8 m at 3.00 m on cross trees, canvas against the wind on three sides, rope rail 1.0 m high, four stays with dead-eyes from below the deck to stones up to 2.1 m from the mast, rope ladder in front. The opening in front is 0.95 m wide and meets a free-standing StairModule_2m pair like LookoutDeck_2m. The deck is walked round the mast; the passage beside it is 0.70 m. Climbing the ladder needs the game's own code.
* **ORRA-2721_FloorPanel_Patched_2m**: Old floor that has been kept going: three boards replaced from joist to joist, a split board held with butterfly keys, knot holes under copper and lead, a new joist bolted to a cracked one below, iron plates on the edge beam. Size and joints of FloorPanel_2m. Repairs stand no more than 4 mm proud.
* **ORRA-2722_FoundationTile_Underpinned_4m**: Plinth that had sunk in the middle and has been underpinned: three brick piers on stone feet with slate wedges packed on top, iron cramps across the crack, some new kerb stones and paving slabs. Size, height and joints of FoundationTile_4m; the repair is on the front (-Y).
* **ORRA-2723_FoundationRamp_IronTracks_2m**: Ramp whose worn boards have been covered with two iron wheel tracks 1.14 m apart (middle to middle), ribbed for grip; some boards, a cleat and the end of one kerb are new. Brick piers under the upper end. Length, height and slope of FoundationRamp_2m, 1.80 m clear between the kerbs. The ribs stand 13 mm high.
* **ORRA-2724_HalfWall_OldDoors_2m**: Half storey made of two old panelled doors laid on their sides, one dark green, one ochre: hinges and a knob are still on them, the lock hole is covered with copper. New cap board, old frame behind. Height, cap line and ends of HalfWall_2m.
* **ORRA-2725_FullWall_ScarfedFeet_2m**: Full storey whose foot had rotted: new weatherboards under a drip rail up to 0.80 m, new feet bolted beside the old posts (seen from inside), some new boards and battens, one hole under sheet lead. Frame, size and ends of FullWall_2m.
* **ORRA-2726_StoneWall_BrickRepair_2m**: Stone wall that has cracked and been stitched: the crack is cut out and filled with toothed brickwork, older below, newer above; tie rods with cast plates on both faces, one long iron strap, cramps, some new stones at the foot. Size, plates and joints of StoneWall_2m.
* **ORRA-2727_WindowWall_TwoSashes_2m**: Window wall made with what was at hand: two old sashes of different size, colour and height, one pane replaced by a board, wall boards of several ages and colours. Glazed and closed as one piece: it does not take the standard frame, unlike WindowWall_2m. Frame line, height and ends match the kit. The glass uses M_BM_HallGlass.
* **ORRA-2728_DoorwayWall_ClosedCartDoor_2m**: Former cart entrance in a stone wall, 1.66 m wide, closed down to a doorway of the standard 1.12 x 2.24 m: brick on one side, boards on the other, a boarded panel under the old lintel. The pintles of the cart doors are still in the jamb; the old sill lies 3 cm below the floor. 0.30 m thick, size and joints of StoneWall_2m and DoorwayWall_2m. Takes DoorwayWall_PatchedLeaf, or the frame and leaf of ORRA-0041 set 4.5 cm back.
* **ORRA-2728_DoorwayWall_PatchedLeaf**: Door leaf put together from a boarded and a panelled door, 1.09 x 2.22 m, on three ledges; copper over the worn corner. Opens outwards by 0 to -100 degrees (Blender angle; positive in Unreal), or inwards by 0 to 90 degrees when no frame stops it.
* **ORRA-2729_GablePanel_StrappedRafter_2m**: Left half of a gable whose rafter had broken: a new timber is bolted and clamped beside it (seen from inside), an iron strap holds the verge board outside, some boards are new or pieced, one hole lies under copper. The right half is the same piece mirrored (scale X = -1). Size, slope and foot of GablePanel_2m.
* **ORRA-2730_AngledCorner_GuardStone**: Cut-off corner of a narrow lane that carts have hit again and again: the lower part rebuilt in stone and brick, iron plates on both posts, two iron bands, a tall guard stone and two kerb stones in front. Diagonal, posts and joints of AngledCorner_Wall; use AngledCorner_Floor behind it. The guard stone stands 0.50 m in front of the wall, still inside the cut-off square.
* **ORRA-2731_EaveExtension_SplicedTails_2m**: Eave with two rotten rafter tails cut back and new ones bolted beside them, one old curved strut in a clamp and two flat iron brackets, a patch of new shakes and a gutter in two parts: new copper on the left, an old board trough on the right that runs into it. The spout throws the water 0.87 m clear of the wall. Overhang and roof line as in EaveExtension_2m; the gutter adds 0.14 m and is closed at both ends.
* **ORRA-2732_RidgeJoint_CopperWrap_2m**: Ridge that has been wrapped in sheet copper over a wooden roll: dark old sheets left and right, a new one with standing seams in the middle, a lead and a copper patch, two iron straps. The ridge beam below is half new and joined with iron plates. Same position and ends as RidgeJoint_2m, 5 cm lower.
* **ORRA-2733_StairModule_NewNosings**: Old stair with new front edges pegged to the worn steps, two of them under an iron strip, two new steps, a new foot scarfed to the right string under an iron plate, cleats under loose steps. Rise, going and ends of StairModule_2m; takes the same handrails. Iron strips stand 2.5 mm proud.
* **ORRA-2734_BalconyModule_IronBrackets_2m**: Balcony whose timber struts have been replaced by green iron joists and brackets with scrolls. The left half keeps its old lattice railing, the right half has an iron one; the middle post, half of the edge beam and some boards are new. Depth, levels and ends of BalconyModule_2m: close the ends with BalconyModule_EndRail. The brackets reach 1.02 m below the floor instead of 1.38 m.
* **ORRA-2735_FenceSection_Mended_2m**: Fence that has been mended with what was there: the rotten post foot is held by a new stub bolted behind it, the broken lower rail is fished and clamped, one board is new, one is cut short, and a woven willow hurdle closes the gap where five boards are missing. Height, posts and rail joints of FenceSection_2m; end a run with FenceSection_EndPost.
* **ORRA-2736_PerimeterWall_Rebuilt_2m**: Yard wall that had fallen in and was built up again: a wedge of new stone with courses of old and new brick on both faces, bricks on edge instead of coping stones above it, one new cover slab. The old wall on both sides runs on into PerimeterWall_2m: same height, thickness and lean.
* **ORRA-2737_SettlementGate_StonePier_4m**: Gate whose right post has been replaced by a stone pier. Half of the beam is new and joined with bolted iron plates, half of the little roof is corrugated iron, the old post wears three iron bands and has one new shore; the name board is cracked and strapped, and blank. Same grid as SettlementGate_4m, 4.00 m; clear way 3.37 m wide and 2.65 m high under the board.
* **ORRA-2738_WorkspaceBay_PatchedRoof_4m**: Work bay that has been kept going: a cast-iron post in place of a lost one, a new foot under the front right post, an iron beam under the sagging back plate, two tie rods with turnbuckles, a patch of new shakes on the front slope and corrugated iron on the back one. The table is an old blue door on two trestles. Free height 2.28 m under the plates, 2.16 m under the iron beam at the back. Plan, posts and joints of WorkspaceBay_4m; bays stand in a row every 4 m.
* **ORRA-2739_LeanToStore_OldSashes_2m**: Lean-to that has been closed with old window sashes and now serves as a potting shed: three sashes of different size and colour in front, one pane covered with lead, two sashes in the roof as lights, two shelves with empty clay pots. The opening at the left is 0.64 m wide and 1.79 m high above the floor: for looking and reaching in, too narrow for the player. Size and joints of LeanToStore_2m: its side boards LeanToStore_SideWall fit. The glass uses M_BM_HallGlass.
* **ORRA-2740_LookoutDeck_SplicedLegs**: Lookout with new lower legs: three of the four posts stand on new timber, joined with half-lapped scarfs at different heights under iron bands; crossed iron rods brace the right side. Every side of the railing is different: old boards, green iron, the panels of an old red door. Deck height, opening and ways up as in LookoutDeck_2m. The ground square stays free to walk under, 2.79 m high.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_BrickFace_Replaced | 1.0 | 1024 px | 1.32 x 0.98 x 0.82, everywhere |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_GravelCompacted_ShellGrit | 2.0 | 2048 px | 1.16 x 1.3 x 1.5, everywhere |
| M_BM_HallGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborPaintRed | 1.0 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_Ochre | 1.0 | 1024 px | 0.36 x 0.235 x 0.085, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Tarred | 2.0 | 2048 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 63 passed clean, 11 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1725_FullWall_HillSide_2m: seam_x: 2 of 296 open seam vertices are more than 1 mm from the opposite edge (worst 3.4 mm); all 482 capped seam vertices lie within 1 mm of the opposite edge
* ORRA-1734_BalconyModule_HillBridge_2m: pivot: origin is 0.020 m outside the bounds
* ORRA-2223_FoundationRamp_SkidRoller: pivot: origin is 0.030 m outside the bounds
* ORRA-2228_DoorwayWall_FloodBoards: pivot: origin is 0.016 m outside the bounds
* ORRA-2234_BalconyModule_NetLoft_2m: texel_density: M_BM_RopeFibre: 4.28x the density its 0.125 m tile implies
* ORRA-2235_FenceSection_SandFence_2m: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-2238_WorkspaceBay_SailRoof_4m: texel_density: M_BM_RopeFibre: 2.05x the density its 0.125 m tile implies
* ORRA-2239_LeanToStore_HalfBoat_2m: pivot: origin is 0.200 m outside the bounds
* ORRA-2723_FoundationRamp_IronTracks_2m: pivot: origin is 0.013 m outside the bounds
* ORRA-2729_GablePanel_StrappedRafter_2m: pivot: origin is 0.040 m outside the bounds
* ORRA-2735_FenceSection_Mended_2m: texel_density: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_HallGlass` has no texture and needs a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* Slots with the endings `_New`, `_Silver`, `_Tarred` and the like are tints of one shared material: same textures, another base colour. The manifest gives the colour of each tint.
* The drift of `ORRA-2235` uses a pale shell gravel. Use the beach material of the map instead where the fence stands on a beach.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes with pieces of Batch_018 and
Batch_034; ground, water and lamp light are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures (needs `Batch_018/source` beside this folder).

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 74 files, no failure; 11 files carry a notice (pivot outside the body, on purpose (6), texture finer or coarser than the nominal tile on a small part (4), seam x (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 74 of 74 (`validation/orientation_report.json`).
* **Walking:** 20 of the 21 pieces that a player walks on or through have no floor that cannot be reached. The exception is `2234`: its net hangs across the middle of the balcony. The net has no collision, so 1.9 m² of floor stay free for the character, but on screen the character walks through the net. This is a geometric check with a stand-in for the character (0.36 m radius, 1.92 m tall), not a walk in Unreal.
* **Joints:** 134 connection planes were measured. 93 meet within 10 mm (largest gap 8.5 mm). At 41 the piece reaches over the plane by more than 10 mm, by the amount listed in `validation/joints.txt`: rough stone at foundation edges (25 to 54 mm), eave boards (about 50 mm), balcony beams that go into the wall (150 mm), roof edges, fence posts, rock faces, gate posts and parts beside the way onto a lookout (up to 620 mm). Leave room for them or let them sink into the neighbour. The point `floor` of `2239` is no joint, it marks the height of the shed floor (0.115 m).

## Known weak points
* Nothing here has been seen in Unreal.
* **Hulls are simple.** The boat store `2239` is one solid block, the vault of `1722` and the hoop of `1737` are built from a few boxes. Use the mesh itself as collision where the player gets close.
* **The slope is 1 : 4 or flat.** There are no pieces for other slopes; bury the feet, the stone bases reach 0.6 to 1.8 m down.
* **No hip and no valley in this batch**, as in Batch_018: roofs end in gables. The panels for hips, valleys and cut corners are in Batch_075.
* **Rule for `1728_DoorwayWall_HillSteps_2m`:** the platform of its steps is the landing and takes up the full 2 m in front of the wall. Do not put a balcony, gallery or lean-to at the same wall foot and floor level (`0234`, `0734`, `1234`, `1734`, `1739`, `2234`, `2734`), and do not use it on the floor of `2230`: both would run into the steps. The list of all measured pairs is in `tools/J_construction_kit`.
* **Climbing** needs the game's own code: rope ladder of `2240`, ladder of the lookouts.
* **Two equal panels side by side show the same stones and boards.** Mix panel types; a repaired panel should stand alone.
* **Heavy pieces:** no mesh has more than 100,000 triangles.
* **Thin things** (net of `2234` and `2238`, ropes, wattle) may shimmer in the distance.
* **Loads are rules of thumb.** Proportions were checked for plausibility, nothing was calculated.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* 11 pieces built again: `1726` pier core, `1727`, `1736`, `1737`, `2225`, `2228`, `2229`, `2230`, `2240`, `2731`, `2736`. Open ends closed, faces in one plane separated. Two `1737` in a row now fit, also `1737` with `0740` and with `2240`; the deck of `2240` reaches the grid line. The left edge of `2225` moves by less than 1 mm towards the grid line. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1722_FoundationTile_HillVault_4m`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. Origin, size, connection points, collision and material names are unchanged.
* `1722_FoundationTile_HillVault_4m`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. The stones of the arch now stand 4 mm behind the plane of the walls that are placed on the tile, so nothing flickers there. Origin, size, connection points, collision and material names are unchanged.
