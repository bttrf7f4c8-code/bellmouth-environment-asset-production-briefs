# Batch_036 - Workshop and trades: compact and expanded versions

Catalog rows **ORRA-0821 to ORRA-0840** (variant V2, compact bench-space) and **ORRA-1321 to ORRA-1340** (variant V3, expanded commercial workshop): 40 assets and two companion pieces (car and door of
the large kiln). They are the small and the large sister of the workshop set `ORRA-0321` to `0340` (Batch_012).

None is a scaled copy. The compact pieces suit one person in a narrow room: they fold, clamp, hang beside a door or hold work and tools in one footprint. The large ones serve a yard or a business with
several workers: four vises on one bench, a kiln on rails, a loom for wide cloth, a hood over two forges. Large iron frames are the dark green riveted iron of the project owner's concept pictures;
cloth and sails use the tanned red, cream, slate and ochre of the earlier sets.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor:** z = 0 is the floor and the front is on -Y (Unreal: +Y). Free-standing pieces have the pivot in the middle of the footprint.
* **Wall racks for boards and offcuts** (`0825`, `1326`): the pivot is on the wall plane, y = 0, at floor level.
* **Hanging pieces:** heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0823` narrow tool board | 0.45 m (lower edge) |
| `0829` ware boards on brackets | 0.8 m (lower end) |
| `0832` small foresail | 2.0 m (hook) |
| `0838` tilt bins | 1.0 to 1.15 m (lower edge) |
| `0839` clamp lamp | the top of a table, clamped to its edge |
| `0840` swinging funnel | 2.1 to 2.35 m (middle of the wall pipe) |
| `1323` tool wall | 0.75 m (lower edge) |
| `1332` whole sail | floor point; its two iron eyes need a beam at 4.86 m |
| `1339` lamp with three shades | the ceiling; it hangs down 1.6 m, so use a ceiling of 3.2 m or more over a bench |
| `1340` hood over two forges | 1.9 to 2.0 m (lower rim) |

## Pieces that go together
* **Kiln `1327`:** three meshes. The car stands on the rails at the points `car inside` or `car outside` and can slide along Y between them; the track has the town gauge of 0.76 m. The door hangs on the
  point `door hinge`: yaw 0 is shut, it opens outwards to the left (0 to 110 degrees). The slab lies 16 cm deep, so the kiln floor is level with the floor around it when the ground is at z = 0.
* **Clamp lamp `0839`** fits every bench of this set; put the pivot on the edge of the table top.
* **Hood `1340`** spans two forges 1.25 m apart, or a forge and an anvil. The pipe above it (0.30 x 0.32 m) is not included; the point is `pipe outlet`.
* **Twin wheels `1328`:** the belt ends at a shaft 2.55 m above the floor (point `line shaft above`).

## Sizes
| Row | Compact (V2) | Expanded (V3) |
|---|---|---|
| 21 Carpenter's bench | bench cupboard with one vise, 1.14 m | island bench with four vises, 2.60 x 1.16 m |
| 22 Tool cabinet | travelling chest with a till, 0.95 m | glazed tool store, 2.36 m wide, 2.2 m high |
| 23 Tool wall | board beside a door, 0.42 m | wall with two-man saws, 3.30 m |
| 24 Sawbuck | folding, three crosses | cradle for a 3.4 m log |
| 25 Planks | thirteen boards standing upright | rack with arms, three tiers, 3.6 m |
| 26 Offcuts | stave tub, 0.55 m | bay with four stalls, 2.18 m |
| 27 Kiln | top-loading kiln for one shelf, 0.77 m | brick kiln on rails, 4.6 m long, chimney 4.6 m |
| 28 Potter's wheel | treadle wheel for standing work | two belt-driven wheels, 2.30 m |
| 29 Drying rack | boards on wall brackets, 1.10 m | trolley with six tiers, 1.97 m |
| 30 Sail table | sailmaker's sitting bench, 1.78 m | loft table with sewing machine, 3.84 m |
| 31 Sailcloth | folded foresail, 0.96 m | rack with five bolts, 1.90 m |
| 32 Hanging sail | small foresail on one hook, 1.8 m | whole lugsail on a hoist, 4.2 m high |
| 33 Mannequin | small form for the table, 0.80 m | platform with three forms, coat and smock |
| 34 Loom | table loom with four levers, 0.70 m | broad loom with overhead beater, 2.4 m |
| 35 Spools | sewing box with fold-out trays | creel with 48 spools |
| 36 Tanner's table | sloping beam for one hide | stone trough, table and rail, 3.1 m |
| 37 Clamp bench | vise on a cast stand | bench with drill, vise and shear, 2.60 m |
| 38 Parts cabinet | twelve tilting bins on the wall | turning cabinet with 128 drawers |
| 39 Bench lamp | clamp lamp with a bendable neck | rise-and-fall lamp with three shades |
| 40 Ventilation hood | swinging copper funnel | riveted hood over two forges with fan drum |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0821_BenchCupboard_FrontVise | primary | 1.19 x 1 x 0.95 | one-off | 15,028 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0822_ToolChest_OpenLid | primary | 1.03 x 0.66 x 0.99 | one-off | 15,714 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0823_NarrowToolRack_DoorSide | primary | 0.42 x 0.21 x 1.36 | one-off | 10,170 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge of the board, mount it at 0.45 m |
| ORRA-0824_FoldingSawbuck_ThinLogs | primary | 1.44 x 1.15 x 1.03 | one-off | 8,381 | 3 | centre at ground level; the logs lie along X |
| ORRA-0825_BoardRack_Upright | primary | 0.92 x 0.48 x 2.59 | one-off | 5,648 | 3 | wall plane at floor level, middle of the rack; it opens to -Y (Unreal: +Y) |
| ORRA-0826_OffcutTub_Staves | primary | 0.66 x 0.61 x 0.95 | one-off | 7,090 | 2 | centre at floor level |
| ORRA-0827_TopKiln_LidRaised | primary | 1.01 x 1.13 x 1.82 | one-off | 17,704 | 4 | centre at floor level; the fire door is on -Y (Unreal: +Y) |
| ORRA-0828_TreadleWheel_StandUp | primary | 0.66 x 0.8 x 1.13 | one-off | 9,742 | 6 | centre of the wheel at floor level; the potter stands on -Y (Unreal: +Y) |
| ORRA-0829_WareBoards_WallBrackets | primary | 1.11 x 0.34 x 1.03 | one-off | 19,236 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower end of the wall posts, mount it at about 0.8 m |
| ORRA-0830_SailmakersBench_ToolTray | primary | 2.01 x 0.85 x 0.69 | one-off | 11,048 | 3 | centre at floor level; the sailmaker sits on the left half, facing -Y (Unreal: +Y) |
| ORRA-0831_FoldedJib_TwoTies | primary | 1.2 x 0.49 x 0.18 | one-off | 16,540 | 1 | centre of the underside; the luff with its hanks is on -X |
| ORRA-0832_SmallJib_OneHook | primary | 0.99 x 0.13 x 1.81 | one-off | 12,516 | 0 | hook plate on the wall (y = 0), room side to -Y (Unreal: +Y); mount the hook at 2.0 m |
| ORRA-0833_BenchForm_Waistcoat | primary | 0.25 x 0.24 x 0.81 | one-off | 18,265 | 3 | centre of the foot, standing surface; the front is on -Y (Unreal: +Y) |
| ORRA-0834_TableLoom_FourLevers | primary | 0.8 x 0.72 x 1.37 | one-off | 15,108 | 3 | centre at floor level; the weaver sits on -Y (Unreal: +Y) |
| ORRA-0835_SewingBox_FoldOutTrays | primary | 0.46 x 0.66 x 0.35 | one-off | 33,586 | 2 | centre of the underside, standing surface |
| ORRA-0836_FleshingBeam_RawHide | primary | 0.99 x 1.52 x 1.01 | one-off | 12,772 | 3 | centre at ground level; the tanner stands at the high end, -Y (Unreal: +Y) |
| ORRA-0837_ViseStand_CastFoot | primary | 0.54 x 0.55 x 1.17 | one-off | 9,368 | 4 | centre of the foot at floor level; the jaws open towards -Y (Unreal: +Y) |
| ORRA-0838_TiltBins_WallRack | primary | 0.68 x 0.29 x 0.72 | one-off | 20,860 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge of the rack, mount it at about 1.0 m |
| ORRA-0839_ClampLamp_BendableNeck | primary | 0.14 x 0.43 x 0.66 | one-off | 14,152 | 3 | front edge of the table top: z = 0 is the top surface, the edge is at y = -0.008, the table lies towards +Y (Unreal: -Y) |
| ORRA-0840_FumeArm_SwingFunnel | primary | 0.97 x 1.33 x 1.07 | one-off | 11,856 | 4 | wall plane (y = 0) at the middle of the wall pipe, room side to -Y (Unreal: +Y); mount it at about 2.1 m |
| ORRA-1321_JoinersIsland_FourVises | primary | 2.6 x 1.79 x 1.11 | one-off | 62,824 | 5 | centre at floor level; vises stand on both long sides; the shutter side is on -Y (Unreal: +Y) |
| ORRA-1322_ToolStore_GlazedDoors | primary | 2.43 x 0.77 x 2.21 | one-off | 63,752 | 2 | centre at floor level; the front is on -Y (Unreal: +Y); the back stands on the wall, 0.26 m behind the pivot |
| ORRA-1323_ToolWall_LongSaws | primary | 3.33 x 0.21 x 1.56 | one-off | 44,016 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge in the middle, mount it at about 0.75 m |
| ORRA-1324_LogCradle_ChainDogs | primary | 3.84 x 1.74 x 1.31 | one-off | 27,033 | 3 | centre at ground level; the log lies along X |
| ORRA-1325_TimberRack_ThreeTiers | primary | 3.74 x 1.21 x 2.32 | one-off | 21,656 | 9 | post line at ground level, middle of the rack; the timber lies on -Y (Unreal: +Y) |
| ORRA-1326_OffcutBay_FourStalls | primary | 2.18 x 0.83 x 1.69 | one-off | 34,350 | 11 | wall plane at ground level, middle of the bay; it opens to -Y (Unreal: +Y) |
| ORRA-1327_CarKiln_ArchDoor | primary | 2.96 x 5.68 x 4.79 | one-off | 69,728 | 10 | middle of the kiln at floor level; the mouth and the rails face -Y (Unreal: +Y) |
| ORRA-1327_CarKiln_WareCar | companion | 1.2 x 2.08 x 1.5 | one-off | 54,890 | 3 | middle of the car at floor level (rail foot); it runs along Y |
| ORRA-1327_CarKiln_HingedDoor | companion | 1.57 x 0.18 x 1.66 | one-off | 5,934 | 2 | hinge axis at floor level; shut at yaw 0, it opens outwards to the left (Unreal: +100 degrees) |
| ORRA-1328_TwinWheels_BeltDrive | primary | 2.3 x 1.38 x 2.68 | one-off | 32,686 | 4 | centre at floor level; the front is on -Y (Unreal: +Y); the potters sit on -Y |
| ORRA-1329_WareTrolley_SixTiers | primary | 1.97 x 0.84 x 2.03 | one-off | 70,312 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1330_LoftTable_SewingMachine | primary | 3.84 x 1.87 x 1.22 | one-off | 69,608 | 7 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1331_ClothRack_FiveBolts | primary | 1.94 x 0.96 x 1.84 | one-off | 44,590 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1332_WholeSail_RepairHoist | primary | 3.49 x 0.67 x 4.2 | one-off | 48,920 | 1 | floor point below the middle of the yard; the two iron eyes sit under a beam at 4.86 m |
| ORRA-1333_FittingForms_CoatAndSmock | primary | 2.24 x 0.86 x 1.75 | one-off | 54,444 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1334_BroadLoom_OverheadBeater | primary | 2.49 x 2.15 x 2.02 | one-off | 34,592 | 6 | centre of the loom at floor level; the weaver sits on -Y (Unreal: +Y) |
| ORRA-1335_SpoolCreel_FortyEight | primary | 1.94 x 1.75 x 1.88 | one-off | 63,008 | 4 | floor point below the middle of the spool frame; the threads run to -Y (Unreal: +Y) |
| ORRA-1336_TannersTable_StoneTrough | primary | 3.53 x 1.1 x 1.98 | one-off | 39,282 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1337_MachineBench_PillarDrill | primary | 2.6 x 0.98 x 1.82 | one-off | 29,878 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1338_RevolvingPartsCabinet_EightSides | primary | 0.97 x 1.08 x 1.81 | one-off | 91,648 | 2 | turning axis at floor level |
| ORRA-1339_RiseFallLamp_ThreeShades | primary | 1.77 x 0.35 x 1.58 | one-off | 28,260 | 6 | ceiling plane in the middle of the lamp; it hangs down 1.6 m |
| ORRA-1340_ForgeHood_FanDrum | primary | 2.57 x 1.23 x 1.9 | one-off | 18,236 | 8 | middle of the lower rim; mount the rim at 1.9 to 2.0 m, the ceiling plates are then at 3.8 to 3.9 m |

### Notes per asset

* **ORRA-0821_BenchCupboard_FrontVise**: Joiner's bench for a narrow room, 1.14 x 0.56 m, top at 0.88 m: painted cupboard below with one door and one drawer standing open, a front vise on two iron rods, bench hook with a rail half sawn, tenon saw, mallet, chisel and square.
* **ORRA-0822_ToolChest_OpenLid**: Painted travelling chest of a joiner, 0.95 x 0.55 m, 0.46 m high shut, the lid stands open: two saws in the lid, a sliding till with chisels, files and pliers, planes, brace, hammer and mallet below. Rope handles at both ends.
* **ORRA-0823_NarrowToolRack_DoorSide**: Tool board for the strip of wall beside a door, 0.42 m wide and 1.36 m high: three hammers, six chisels in slotted rails, square, spokeshave, two small drawers and two pots. Mount the lower edge at about 0.45 m.
* **ORRA-0824_FoldingSawbuck_ThinLogs**: Sawbuck that folds flat, 0.72 m long, 0.77 m high: three crosses on one iron rod, held open by two ropes. Three thin logs, a bow saw standing in its cut, five sawn billets and sawdust.
* **ORRA-0825_BoardRack_Upright**: Boards stored upright where a long stack does not fit: rack 0.92 x 0.47 m on the wall with thirteen planed boards of 1.7 to 2.5 m in three bays, held by a rope.
* **ORRA-0826_OffcutTub_Staves**: Old stave tub, 0.55 m across, with eighteen weathered offcuts and three round ends standing in it, up to 0.95 m high. Some pieces still carry their nails.
* **ORRA-0827_TopKiln_LidRaised**: Small kiln for one shelf of cups, 0.77 m across: riveted iron jacket on three feet, brick lining, fire door, spy hole, and a lid swung up on its counterweight. The flue pipe is 12 cm wide and ends open at 1.75 m.
* **ORRA-0828_TreadleWheel_StandUp**: Potter's wheel worked by a foot treadle, for standing work in a narrow place: frame 0.66 x 0.62 m, wheel at 0.93 m. Crank, connecting rod and iron flywheel are modelled in one pose; they do not turn.
* **ORRA-0829_WareBoards_WallBrackets**: Three pairs of ware boards on two wall brackets, 1.10 m wide, 0.33 m deep: jugs, bowls, cups, crocks and plates drying. Mount the lower end at about 0.8 m.
* **ORRA-0830_SailmakersBench_ToolTray**: Bench on which a sailmaker sits to sew, 1.78 x 0.38 m, seat at 0.41 m: tool tray and tool strip on the right, a canvas with a tan patch over the seat, twine, wax, shears and a bag at the end.
* **ORRA-0831_FoldedJib_TwoTies**: Small foresail of tanned canvas, folded to 0.96 x 0.44 m and 0.17 m high, held by two canvas ties: luff rope with five bronze hanks, clew ring with a short sheet.
* **ORRA-0832_SmallJib_OneHook**: Small tanned foresail hanging from one iron hook, 1.8 m long and about 1.0 m wide at the foot: rope edges, six bronze hanks, a cream patch sewn on three sides with the needle still hanging. No collision.
* **ORRA-0833_BenchForm_Waistcoat**: Small dress form for the table, 0.80 m high, with a slate-blue waistcoat being fitted: three panels, brass buttons, pins and a pin cushion on the neck.
* **ORRA-0834_TableLoom_FourLevers**: Table loom on a trestle, 0.70 x 0.72 m, 1.32 m high: four shafts worked by hand levers, 48 warp threads in a pointed draft, an ochre cloth with stripes on the front beam, ratchets with cranks and a shuttle.
* **ORRA-0835_SewingBox_FoldOutTrays**: Sewing box with four trays folded out on brass links, 0.45 x 0.66 m open: fourteen spools, five skeins, buttons, needles, thimble, shears, pin cushion and folded cloth in the base.
* **ORRA-0836_FleshingBeam_RawHide**: Tanner's beam for one hide: half-round of six staves sloping from 0.98 m to the floor, two splayed legs, a wet raw hide drawn over it, a two-handled curved knife, bucket and brush. It takes a third of the floor of the table ORRA-0336.
* **ORRA-0837_ViseStand_CastFoot**: Iron vise on its own cast stand, foot 0.54 m across, jaws at 1.14 m: turntable with a locking lever, round tray with small tools, hammer and file on hooks, a copper pipe with a brass union in the jaws.
* **ORRA-0838_TiltBins_WallRack**: Wall rack with twelve small wooden bins that tip forward, 0.66 x 0.67 m, 0.19 m deep. Three stand tipped open with nails, brass screws and wooden pegs. Brass label frames are blank. Mount the lower edge at about 1.0 m.
* **ORRA-0839_ClampLamp_BendableNeck**: Lamp that clamps to a table top up to 65 mm thick, 0.35 m high: bendable brass neck, small enamelled shade, green outside and cream inside, cable with a plug. The bulb is emissive; put a spot light of about 70 degrees in the shade. The pose is fixed.
* **ORRA-0840_FumeArm_SwingFunnel**: Extraction pipe over one work place: 12 cm copper pipe from the wall, brass swivel, arm of 0.8 m swung 35 degrees to the side, damper wheel and a copper funnel 0.41 m across. The pipe is closed at the wall plate; mount the pipe middle at about 2.1 m.
* **ORRA-1321_JoinersIsland_FourVises**: Bench for four joiners, 2.60 x 1.16 m, top at 0.88 m: vises on both long sides, tool well with a tool rail between the tops, two painted blocks with sixteen drawers (one open), timber on the shelf, a louvred shutter in clamps. Tools and shavings are part of the mesh.
* **ORRA-1322_ToolStore_GlazedDoors**: Tool store of a joiner's shop, 2.36 x 0.52 m, 2.21 m high: eighteen drawers below (one open), above them three glazed sliding doors, the right-hand bay stands open. Planes, saws, hammers, chisels, braces and augers inside. The doors are fixed in this position.
* **ORRA-1323_ToolWall_LongSaws**: Tool wall for a shipyard or joiner's shop, 3.30 x 1.50 m on four iron posts: two two-man saws of 1.4 and 1.5 m, three hand saws, bow saw, two axes, adze, four augers, drawknives, callipers, planes, files and a shelf. Mount the lower edge at about 0.75 m.
* **ORRA-1324_LogCradle_ChainDogs**: Cradle for sawing long logs, three heavy trestles on two runners: an oak log of 3.4 m and 41 cm held down by two chains, a two-man saw halfway in the cut, wedge, maul, two sawn rounds and sawdust.
* **ORRA-1325_TimberRack_ThreeTiers**: Timber rack of a yard: three riveted green posts 2.3 m high with arms, loaded with seven squared beams of 3.6 m, fifteen planed planks on battens and a tied bundle of twenty-four laths. Brass label frames are blank. Two racks back to back make a double row.
* **ORRA-1326_OffcutBay_FourStalls**: Bay of four stalls for offcuts, 2.18 x 0.83 m, 1.39 m high: long ends stand in two stalls, short ends are stacked in the other two with the cut face to the front. About 150 weathered pieces, all modelled.
* **ORRA-1327_CarKiln_ArchDoor**: Pottery kiln that a loaded car is rolled into, 2.5 x 4.6 m on the ground, chimney 4.6 m: real brick vault 1.36 m wide inside, four fire boxes, iron buckstays with tie rods, rails of the town gauge (0.76 m). The mouth is open; car and door are separate meshes. The chimney needs an opening in a roof.
* **ORRA-1327_CarKiln_WareCar**: Car for the kiln, 1.20 x 1.92 m, for the 0.76 m track: iron frame with brick deck, two levels of shelves on props and about eighty pots, highest point 1.56 m. It clears the walls of the kiln by 8 cm at each side.
* **ORRA-1327_CarKiln_HingedDoor**: Door of the car kiln: arched iron plate with a riveted rim, brick lining, two strap hinges, locking bar with a hand wheel and a plugged spy hole. Place it on the point 'door hinge'. Range 0 to 110 degrees.
* **ORRA-1328_TwinWheels_BeltDrive**: Bench with two driven throwing wheels, 2.30 x 0.86 m: copper splash rings, foot pedals, flat belts and gear cases on a shaft behind the frame; a belt runs up to a shaft under the ceiling (2.55 m). One jug and one bowl in work. Belts and wheels are one mesh and do not turn.
* **ORRA-1329_WareTrolley_SixTiers**: Drying trolley on four castors, 1.97 x 0.76 m, 2.0 m high: green iron frame, eleven loose boards on six tiers with about eighty unfired pots, a damp cloth over one end. One board place at the top is free.
* **ORRA-1330_LoftTable_SewingMachine**: Work table of a sail loft, 3.84 x 1.50 m, top at 0.74 m: heavy sewing machine of an own design with a treadle drive, a tanned sail panel under the needle that hangs over the back edge, cloth bolts on the shelf, brass measuring strip, shears, spools and grommets.
* **ORRA-1331_ClothRack_FiveBolts**: Rack for five bolts of cloth, 1.90 x 0.96 m, 1.84 m high: green iron ends, cloth 1.52 m wide in canvas, tanned sailcloth, stripes, ochre and slate blue, ends hanging free, folded cloth and rope on the lower shelf. The bolts lie on open cups and could be lifted out if they were made separate meshes.
* **ORRA-1332_WholeSail_RepairHoist**: Tanned lugsail on its yard, hoisted under a roof beam to be repaired, 3.4 m wide and 4.2 m high: sewn cloths, two reef bands with lines, rope edges, corner patches and three repair patches. Needs a beam at 4.86 m; the free foot leaves 0.8 m to the floor.
* **ORRA-1333_FittingForms_CoatAndSmock**: Fitting platform of a tailor, 2.24 x 0.87 m, with three padded forms: a long slate-blue coat with pinned hem line and brass buttons, a sage smock with gathered stitching, and a bare child-size form with a tape measure. Forms and clothes are one mesh.
* **ORRA-1334_BroadLoom_OverheadBeater**: Loom for wide cloth, 2.4 x 2.2 m with the bench, 2.0 m high: overhead beater, four shafts on rollers, six treadles, 132 warp threads, slate cloth with ochre and cream stripes 1.72 m wide, iron ratchet wheels, two shuttles. One mesh; no part moves.
* **ORRA-1335_SpoolCreel_FortyEight**: Creel for warping, 1.94 x 1.6 m, 1.88 m high: forty-eight spools in eight colours, every thread runs through a brass ring to the guide comb and from there as one strand into a tub. One mesh.
* **ORRA-1336_TannersTable_StoneTrough**: Wet work place of a tannery, 3.1 x 1.1 m: trough of stone slabs with a copper pipe and brass tap, table with a hide and a two-handled knife, five finished hides on the shelf, a rail with two hides behind the table, 1.97 m high.
* **ORRA-1337_MachineBench_PillarDrill**: Fitter's bench, 2.60 x 0.78 m on cast green legs: pillar drill 0.89 m high with a feed wheel, vise, lever shear with a sheet of copper, bar iron and copper pipe on the shelf. All machines are of an own design without marks.
* **ORRA-1338_RevolvingPartsCabinet_EightSides**: Turning cabinet for small parts, eight sides, 0.96 m across, 1.65 m high: 112 small drawers and sixteen larger ones on a cast green foot, two drawers open with nuts and bolts, blank brass label frames. It turns round the pivot if the foot is hidden or left standing; the foot is part of the mesh.
* **ORRA-1339_RiseFallLamp_ThreeShades**: Lamp over a large work bench, 1.77 m long: brass bar with three enamelled shades, green outside and cream inside, held by two cords over rollers with a cast counterweight. The bulbs are emissive; put spot lights of about 90 degrees on the three light points. The height is fixed in the mesh.
* **ORRA-1340_ForgeHood_FanDrum**: Hood over two forges or a forge and an anvil, 2.5 x 1.16 m: two riveted green iron bells, both sucked by one fan drum with a motor, dampers with levers, four hanger rods. The outlet for the roof pipe is a square of 0.30 x 0.32 m at 1.62 m above the rim.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LeatherTan_Raw | 0.5 | 1024 px | 1.75 x 1.75 x 1.7, everywhere |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WetClay | 0.5 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_WoolCheck | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 24 passed clean, 18 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0822_ToolChest_OpenLid: texel_density: M_BM_RopeFibre: 2.1x the density its 0.125 m tile implies
* ORRA-0823_NarrowToolRack_DoorSide: texel_density: M_BM_RopeFibre: 3.55x the density its 0.125 m tile implies
* ORRA-0824_FoldingSawbuck_ThinLogs: texel_density: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies
* ORRA-0825_BoardRack_Upright: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-0826_OffcutTub_Staves: texel_density: M_BM_RopeFibre: 2.37x the density its 0.125 m tile implies
* ORRA-0830_SailmakersBench_ToolTray: texel_density: M_BM_DyedClothAtlas: 2.33x the density its 1.0 m tile implies; M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies
* ORRA-0831_FoldedJib_TwoTies: texel_density: M_BM_RopeFibre: 2.4x the density its 0.125 m tile implies
* ORRA-0832_SmallJib_OneHook: texel_density: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies
* ORRA-0834_TableLoom_FourLevers: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 4.2x the density its 1.0 m tile implies
* ORRA-0835_SewingBox_FoldOutTrays: texel_density: M_BM_DyedClothAtlas: 4.46x the density its 1.0 m tile implies
* ORRA-1323_ToolWall_LongSaws: texel_density: M_BM_RopeFibre: 3.26x the density its 0.125 m tile implies
* ORRA-1325_TimberRack_ThreeTiers: texel_density: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies
* ORRA-1327_CarKiln_WareCar: pivot: origin is 0.060 m outside the bounds
* ORRA-1327_CarKiln_HingedDoor: pivot: origin is 0.095 m outside the bounds
* ORRA-1327_CarKiln_HingedDoor: degenerate_triangles: 4 of 5934 triangles have (near) zero area
* ORRA-1330_LoftTable_SewingMachine: texel_density: M_BM_DyedClothAtlas: 2.63x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.46x the density its 0.125 m tile implies
* ORRA-1331_ClothRack_FiveBolts: texel_density: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies
* ORRA-1332_WholeSail_RepairHoist: pivot: origin is 0.659 m outside the bounds
* ORRA-1332_WholeSail_RepairHoist: texel_density: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies
* ORRA-1334_BroadLoom_OverheadBeater: texel_density: M_BM_RopeFibre: 3.95x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Lamp bulbs** (`0839`, `1339`) use `M_BM_LampGlow`: emissive colour, about 6 to 10. Real light comes from a spot light on the light points in the manifest.
* **Glass doors** of `1322` use the clear pane material: Translucent or Masked, whichever the project uses for windows.
* **Wet hides and water:** the red channel of the vertex colour holds the wetness; the trough and the tubs use the standing-water material of Batch_010.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show eight work places with the
finished meshes; walls, floors, beams, paving, the two hearths under the hood and one plain table are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the work places.

## Tests
* **Re-import:** all 42 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **Machines:** the sewing machine, the pillar drill, the shear and the fan drum are of an own design and carry no maker's mark. They look driven by small electric motors, treadles or belts. If Bellmouth's
  workshops should have no motors, say so; the drums on `1337` and `1340` can then be replaced by a crank or a belt.
* **Animal hides** (`0836`, `1336`) are plain skins without blood or heads. If the project prefers no hides at all, leave these two rows out.
* **The wave mark** on the sewing machine is plain ornament and stands for nobody.

## Known weak points
* Nothing here has been seen in Unreal.
* **Machines do not move.** Wheels, belts, looms, vises and lamps are modelled in one pose; only the kiln car and the kiln door are separate.
* **Tools, pots and cloth are part of each mesh** and cannot be picked up one by one.
* **Cloth does not move.** The hanging sails are stiff meshes.
* **Small hanging pieces have simple collision or none** on purpose; see the asset table.
* **Heavy pieces:** the turning cabinet `1338`, the kiln `1327`, the creel `1335` and the tool store `1322` have many small parts. Use Nanite, or a reduced LOD for distance.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1327_CarKiln_ArchDoor`: the sawn end of the rail is closed over its whole height. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1327_CarKiln_ArchDoor`: 107 places where brick or mortar faces shared a plane are gone (3 small ones on hidden undersides are left), and mortar fills the black gaps between the door arch and the front wall. The outer size changes by up to 2.6 mm. Origin, connection points, collision and material names are unchanged.
* `0821`, `0822`, `0823`, `1321`, `1322`, `1323` and `1338`: on the drawer bottoms and, in `1338`, the upright partitions, the grain of the wood now runs along the board, before it ran across it. Origin, connection points, collision and material names are unchanged.
