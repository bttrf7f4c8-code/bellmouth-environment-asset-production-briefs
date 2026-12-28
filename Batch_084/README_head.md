# Batch_084 - Third pass on the concept pictures

Batch_082 listed what still differed between the layouts and the concept pictures. This folder holds **@N@ meshes** made from that list, and seven layouts once more with these pieces in place.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Harbour
* `1406_CabinBoat11m_GreenHull`: the boat that lies in front in two of the pictures. 11 x 3.8 m, pointed at both ends, dark green hull with a cream stripe, thick rope round the bow, varnished cabin with sloping windows, open on both sides, inside a made-up bunk, shelf with books and the helm; tanned sail furled on its boom, green crane arm, cases and a chart table on the foredeck. Pivot on the waterline amidships, bow towards +X. Links: `boarding`, `fender ... 1` to `4` on both sides (hang `0909_BoatFender_CorkInNet` of Batch_077 there), `mooring line ...`, `lamp cabin`, `lamp helm`, `crane hook`.
* `0085_MooringLine_Slack4m4`, `0085_MooringLine_FallingAway4m`: two more lines for the iron mushroom bollard: to a boat that lies level with the quay, and down to a boat 0.65 m lower.

## 2. Farm
`1216_LongGlasshouse_...`: a second glasshouse, with a pitched roof that bends down to a low front wall and long roof lights that stand open, as in the farm picture. Bays of 3 m, any number in a row.

| Piece | Use |
|---|---|
| `_Bay3m`, `_VentBay3m`, `_DoorBay3m` | plain bay, bay with the open roof light, bay with the door opening. Pivot: start of the bay on the outer face of the front wall |
| `_Gable` | end wall. At the start of the row at x = 0; at the far end turned by 180 degrees |
| `_DoorLeaf` | sliding door on rollers. Place it at the link `door leaf shut` or `door leaf open` of the door bay, same yaw as the bay |
| `_DownPipe` | copper pipe with a green foot from the gutter to just above the ground, at a joint between two bays |

`1216_GlassHall_VineRow` of Batch_025 fits inside.

## 3. River bridge
Pieces for the stone bridge of Batch_027 (`1116_StoneBridge_...`), same road height, width and joints:

| Piece | Takes the place of |
|---|---|
| `_RiverPier_LowPyramid` | `_RiverPier`: low battered pier with a stepped pyramid instead of a drum with a cone |
| `_FloodArch_Wide` (4.6 m) | first part of `_FloodArch_RoundDoor`: the arch alone, wider |
| `_BatteredAbutment_BronzeDoor` (6.0 m) | second part: leaning wall with sloping coping and a round-headed bronze door in a deep niche |
| `_PierPipe_OverParapet` | `_ClampedPipe_LeftHand`: rises from the pyramid and goes over the parapet. Put it 1.0 m after the start of the pier |

The door does not open. Its rings are plain rings and stand for nothing.

Moss and stones for the river:

| Piece | Use |
|---|---|
| `_RiverMoss_PierLowPyramid`, `_RiverMoss_AbutmentBronzeDoor` | thick moss grown on exactly this pier and this abutment. Same place, same turn, same scale as the bridge piece. The water line lies at z = -5.0. Leave them out for a clean bridge |
| `1156_RiverStones_LooseSpread4m` | about 4 x 3 m of loose round stones from walnut to loaf size. Tilt it to the slope of the bank |
| `1156_RiverStones_WaterWornGroup` | two large and four small round stones, some moss |
| `1156_RiverBoulder_WaterWorn` | one round boulder, 1.5 m, with moss on its back |

The library had gravel beds and angular rocks, but no loose round river stones and no thick moss at the water line; both stand out in the concept picture.

## 4. Pump hall and gorge
* `1260_PumpHall_RibCoverPlates`: closes a rib of the hall (`1260_PumpHall_ArchedBay`) to a box with rows of rivets. One at every joint between bays, x = 0, 4, 8 ...
* `1249_CopperMain_Bay4m`, `1249_CopperMain_EndCap`: copper pipe along the wall, one piece per bay, with a short valved branch into the wall.
* `1249_SluiceStand_BigScrew`: green stand with a coarse screw and hand wheel for the crest of the weirs.
* `1260_PumpHall_KerbStone_Towel`: kerb stone with a brown bath towel thrown over it.
* `1248_MainPipe_CopperBendsOverFlange`: four copper pipes that climb over a flange of the big main.

## 5. Street
`1120_LaneSteps_IronRails_2m45`: fourteen steps up to 2.45 m between side walls, with green rails; the two lowest steps reach out on the open side.

## 6. Hills
`1140_FarHill_RockyScrub260m` and `1140_FarHill_RockyRidge380m`: hills with rock between scrub and trees, for the engine house, river and farm pictures. The trees are the tree pictures of Batch_082 (`M_BM_TreeCards`). For distances of more than about 120 m.

## 7. The layouts
Seven layouts of Batch_082 once more. Each folder `validation/scenes/<name>/` holds `placements.csv` (Unreal values), `layout.json` and the overlap check. Import the batches in the list first. The ground in the pictures is a stand-in (`ground.json`), not a mesh for the game. Triangles are the sum of all placed pieces in millions, without levels of detail (Batch_081 and Batch_083 have lighter plants).

@TABLE@

`market`, `garden` and `airfield` stay as they are in Batch_082, `kitchen` as in Batch_080, `spring` as in Batch_079. People and animals of the pictures are missing in all of them: characters are not part of this library.
