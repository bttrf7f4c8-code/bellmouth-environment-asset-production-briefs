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
