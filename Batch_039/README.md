# Batch_039 - Containers, resources and inventory props: carryable and freight versions

Catalog rows **ORRA-0881 to ORRA-0900** (variant V2, compact carryable form) and **ORRA-1381 to ORRA-1400** (variant V3, large freight form): 40 assets. They are the small and the large sister of the container
set `ORRA-0381` to `0400` (Batch_014).

None is a scaled copy. The compact pieces are things one person carries by a strap, a handle or a pole: a keg with a tap, a tub for the back, a stack of crocks in an iron carrier, a survey case. The freight
pieces are what a crane, a cart or two porters move: crates under a net, a machine crate with a chain sling, a tank in an iron cage, a skip full of salvaged pipes. Green painted iron, brass valves and
oiled wood follow the project owner's concept pictures.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
The pivot of every piece is in the middle of its footprint at floor level (z = 0). The front is on -Y (Unreal: +Y). The tool cart `1394` points with its handles to +X.

## Stacking and combining
* **Crates:** the post box `0881` and the braced crate `0882` have flat lids: one more piece of the same kind can stand on top. Use the height in the asset table.
* **Pallet:** `1381` and `1391` stand on pallets 13.5 cm high with fork openings of 6.5 cm on the long sides.
* **Lifting points:** `1382`, `1386` and `1400` have iron lugs with a real hole; `1383` has a ring on each post; the vat `1387` hangs on its two trunnions and brings its own lifting beam.
* **Hand pieces** have simple hulls and fit an inventory: the largest compact piece is the braced crate `0882` with poles for two people.

## Sizes
| Row | Carryable (V2) | Freight (V3) |
|---|---|---|
| 81 Small closed wooden crate | post box with a sliding lid, 0.43 m | twelve crates on a pallet under a rope net, 1.23 m high |
| 82 Large reinforced shipping crate | crate on two poles, 1.74 m over the poles | machine crate with hatch and chain sling, 2.70 m |
| 83 Open empty crate | bottle crate with twelve cells | bulk bin with a drop side, 1.60 m |
| 84 Split crate debris | burst box tipped on a stone | remains of a freight crate on 3.5 x 2.7 m |
| 85 Round wooden barrel | shoulder keg with a brass tap | six casks, three high, 2.36 m |
| 86 Metal-banded supply barrel | supply keg with a screw lid | tank in an iron cage, 1.63 m high |
| 87 Open barrel container | tub worn on the back | brine vat with a lifting beam, 1.48 m |
| 88 Stackable ceramic jars | four crocks in an iron carrier | six jars in a crate of straw, 1.38 m |
| 89 Clay storage amphora | hand amphora in a rope net | rack with twelve places, 2.29 m |
| 90 Woven supply basket | pack basket with a blanket roll | rolling hamper with canvas lining, 1.18 m |
| 91 Canvas drawstring sack | pouch with net floats | bulk sack with four loops on a pallet, 1.1 m |
| 92 Flat sealed parcel | bundle of sealed letters | two wrapped panels on an A-frame, 2.10 m |
| 93 Rolled blanket cargo bundle | bed roll with a sling | pressed bale of nine blankets, 1.20 m |
| 94 Wooden tool caddy | nail box with six cells | two-wheeled tool cart, 1.63 m |
| 95 Small leather satchel | belt pouch with a notebook | pair of post panniers on a trestle, 0.80 m |
| 96 Weatherproof equipment case | survey case, open | expedition case with a pressure valve, 1.52 m |
| 97 Glass specimen jar | six glass tubes in a carrier | large jar in a transport cage, 1.05 m high |
| 98 Mineral sample tray | folding cabinet with twenty stones | five trays of drill cores, 1.18 m |
| 99 Wrapped fabric supply roll | two bolts in a strap handle | three rolls of sailcloth on a skid, 2.51 m |
| 100 Tagged salvaged parts container | sheet-iron tub with tagged fittings | skip with pipes, gears and valves, 2.25 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0881_PostBox_SlidingLid | primary | 0.45 x 0.21 x 0.32 | one-off | 6,002 | 1 | centre of the underside |
| ORRA-0882_BracedCrate_TwoPoles | primary | 1.74 x 0.66 x 0.64 | one-off | 13,608 | 3 | centre of the underside |
| ORRA-0883_BottleCrate_TwelveCells | primary | 0.46 x 0.36 x 0.27 | one-off | 5,364 | 5 | centre of the underside |
| ORRA-0884_BurstBox_OnStone | primary | 0.92 x 0.71 x 0.43 | one-off | 9,770 | 1 | centre of the scatter at ground level |
| ORRA-0885_ShoulderKeg_BrassTap | primary | 0.37 x 0.27 x 0.43 | one-off | 7,278 | 2 | centre of the underside |
| ORRA-0886_SupplyKeg_ScrewLid | primary | 0.37 x 0.32 x 0.58 | one-off | 10,038 | 2 | centre of the underside |
| ORRA-0887_BackTub_ShoulderStraps | primary | 0.5 x 0.44 x 0.6 | one-off | 16,740 | 9 | centre of the underside |
| ORRA-0888_CrockStack_IronCarrier | primary | 0.2 x 0.18 x 0.44 | one-off | 11,580 | 2 | centre of the underside |
| ORRA-0889_HandAmphora_RopeNet | primary | 0.24 x 0.24 x 0.51 | one-off | 13,396 | 1 | centre of the underside |
| ORRA-0890_PackBasket_BlanketRoll | primary | 0.45 x 0.45 x 0.59 | one-off | 42,688 | 2 | centre of the underside |
| ORRA-0891_FloatPouch_BrassEyelets | primary | 0.39 x 0.31 x 0.31 | one-off | 14,334 | 1 | centre of the underside |
| ORRA-0892_LetterBundle_WaxSeals | primary | 0.38 x 0.31 x 0.08 | one-off | 10,276 | 1 | centre of the bundle, underside |
| ORRA-0893_BedRoll_ShoulderSling | primary | 0.57 x 0.29 x 0.35 | one-off | 9,898 | 1 | centre underneath, the roll lies along X |
| ORRA-0894_NailTote_SixCells | primary | 0.4 x 0.29 x 0.23 | one-off | 14,548 | 2 | centre of the underside |
| ORRA-0895_BeltPouch_Notebook | primary | 0.33 x 0.26 x 0.16 | one-off | 9,528 | 2 | centre of the pouch, underside |
| ORRA-0896_SurveyCase_OpenLid | primary | 0.39 x 0.38 x 0.36 | one-off | 8,864 | 2 | centre of the underside |
| ORRA-0897_VialRack_SixSamples | primary | 0.34 x 0.08 x 0.23 | one-off | 10,844 | 2 | centre of the underside |
| ORRA-0898_PocketCabinet_TwentyStones | primary | 0.3 x 0.45 x 0.08 | one-off | 5,596 | 2 | hinge line, underside; the open tray is on -Y |
| ORRA-0899_ClothBolts_StrapPair | primary | 0.69 x 0.24 x 0.21 | one-off | 10,956 | 1 | centre of the underside |
| ORRA-0900_PartsTub_WireTags | primary | 0.44 x 0.31 x 0.42 | one-off | 11,398 | 1 | centre of the underside |
| ORRA-1381_CratePallet_RopeNet | primary | 1.2 x 0.82 x 1.23 | one-off | 50,214 | 2 | centre of the underside |
| ORRA-1382_MachineCrate_ChainSling | primary | 2.7 x 1.82 x 1.78 | one-off | 57,708 | 2 | centre of the underside |
| ORRA-1383_BulkBin_DropSide | primary | 1.61 x 1.19 x 1.12 | one-off | 18,512 | 6 | centre of the underside |
| ORRA-1384_BurstFreightCrate_Field | primary | 3.75 x 3.01 x 1.09 | one-off | 34,450 | 4 | centre of the crate base at ground level |
| ORRA-1385_CaskPyramid_SixOnDunnage | primary | 2.36 x 0.94 x 1.98 | one-off | 37,078 | 2 | centre of the pile at floor level; the marked heads face -Y (Unreal: +Y) |
| ORRA-1386_CageTank_BottomValve | primary | 1.46 x 1.43 x 1.63 | one-off | 27,824 | 7 | centre of the underside |
| ORRA-1387_BrineVat_LiftingBeam | primary | 1.88 x 1.47 x 1.11 | one-off | 13,012 | 12 | centre of the underside |
| ORRA-1388_JarFreight_StrawCrate | primary | 1.73 x 1.28 x 0.88 | one-off | 40,058 | 3 | centre of the underside |
| ORRA-1389_AmphoraRack_TwelvePlaces | primary | 2.35 x 0.97 x 1.18 | one-off | 41,614 | 2 | centre of the underside |
| ORRA-1390_FreightHamper_OnWheels | primary | 1.29 x 0.86 x 0.82 | one-off | 97,890 | 5 | centre of the underside |
| ORRA-1391_BulkSack_FourLoops | primary | 1.1 x 1.03 x 1.39 | one-off | 33,180 | 2 | centre of the underside |
| ORRA-1392_PanelFreight_AFrame | primary | 2.1 x 1.04 x 1.5 | one-off | 11,200 | 4 | centre of the underside |
| ORRA-1393_BlanketBale_IronBands | primary | 1.2 x 0.83 x 0.92 | one-off | 42,506 | 1 | centre of the underside |
| ORRA-1394_SiteToolCart_TwoWheels | primary | 1.64 x 0.93 x 1.83 | one-off | 19,924 | 9 | centre of the box at ground level; handles at +X |
| ORRA-1395_PostPanniers_OnSaddleFrame | primary | 0.8 x 0.9 x 1.18 | one-off | 21,238 | 4 | centre of the underside |
| ORRA-1396_ExpeditionCase_PressureValve | primary | 1.57 x 0.9 x 0.85 | one-off | 25,140 | 2 | centre of the underside |
| ORRA-1397_GreatJar_TransportCage | primary | 0.78 x 0.72 x 1.08 | one-off | 18,794 | 1 | centre of the underside |
| ORRA-1398_CoreTrays_FiveHigh | primary | 1.21 x 0.48 x 0.52 | one-off | 22,050 | 1 | centre of the underside |
| ORRA-1399_SailclothRolls_ThreeOnSkid | primary | 2.56 x 0.84 x 0.8 | one-off | 31,382 | 2 | centre of the underside |
| ORRA-1400_SalvageSkip_LiftingLugs | primary | 2.32 x 1.67 x 1.26 | one-off | 40,356 | 2 | centre of the underside |

### Notes per asset

* **ORRA-0881_PostBox_SlidingLid**: Small post box with a sliding lid that stands 8.5 cm open over packing straw, finger joints and a rope bail with a wooden grip: 0.36 x 0.21 m, 0.19 m high, 0.32 m with the bail. The lid is modelled in this position and does not move.
* **ORRA-0882_BracedCrate_TwoPoles**: Reinforced crate that two people carry: 0.80 x 0.55 m, 0.65 m high, braced frame, iron corners, hasp with a padlock and two 1.72 m bearing poles in forged stirrups. The poles are part of the mesh.
* **ORRA-0883_BottleCrate_TwelveCells**: Empty bottle crate with twelve cells, 0.46 x 0.35 m, 0.27 m high, hand holes in both ends and an iron band. One cork and some straw are left inside. A cell is about 10 x 10 cm.
* **ORRA-0884_BurstBox_OnStone**: A small box that fell and burst: it lies crooked on a stone with one side stove in, its iron band sprung open, three torn boards, bent nails, splinters and straw in front, all within 1.0 x 0.8 m. Only the box has collision. The large crate remains are ORRA-0384 and ORRA-1384.
* **ORRA-0885_ShoulderKeg_BrassTap**: Keg of about 9 litres to carry on the shoulder, 0.30 m long and 0.22 m thick, brass hoops, two wooden feet, tap and bung; the wide leather strap stands up as if just put down. The casks ORRA-0385 (cradle) and ORRA-1385 (stack) are full size.
* **ORRA-0886_SupplyKeg_ScrewLid**: Watertight supply keg for dry goods, 25 litres, 0.32 m wide, 0.42 m high (0.57 m with the bail): green painted staves, five iron bands, an iron neck with a brass screw lid and a wire bail with a wooden grip. The label plate is blank.
* **ORRA-0887_BackTub_ShoulderStraps**: Open tub for carrying on the back, 0.45 x 0.30 m at the rim, 0.60 m high: coopered staves, flat back with two leather pads and two shoulder straps (on +Y), a copper dipper inside. The collision is hollow. For fish, fruit or wet washing.
* **ORRA-0888_CrockStack_IronCarrier**: Four glazed crocks that stack foot into rim, held in an iron carrier with a wooden grip and a brass bar across the lid: 0.19 m wide, 0.44 m high. The crocks are 16 cm across and carry a plain slip band. The big storage jars are ORRA-0388 and ORRA-1388.
* **ORRA-0889_HandAmphora_RopeNet**: Hand-size amphora with a foot to stand on, 0.23 m wide, 0.43 m high, corked and sealed with wax, in a knotted rope net with two carrying cords that stand together at 0.50 m. The large pointed amphora is ORRA-0389; twelve of them stand in the rack ORRA-1389.
* **ORRA-0890_PackBasket_BlanketRoll**: Pack basket for the back, 0.43 x 0.29 m, 0.48 m high (0.60 m with the blanket roll): every willow rod is modelled, waxed cover sheet with two buckled straps, a blanket roll on top, leather harness on +Y. The travelling hamper is ORRA-0390, the freight hamper ORRA-1390.
* **ORRA-0891_FloatPouch_BrassEyelets**: Open canvas pouch, 0.30 m wide, 0.31 m high, with a rolled rim, eight brass eyelets and a drawcord with two wooden beads; it is full of cork net floats, one lies beside it. The closed sea bag is ORRA-0391.
* **ORRA-0892_LetterBundle_WaxSeals**: Seven flat letters and packets of different size tied with a cord and a bow, the top one closed with a wax seal; one more sealed letter lies in front. Bundle 0.25 x 0.18 m, 7 cm high. The seal is our own ring over waves, nothing is written on the covers. The single parcel is ORRA-0392.
* **ORRA-0893_BedRoll_ShoulderSling**: One blanket rolled in a waxed ground sheet, 0.56 m long and 0.17 m thick, with two buckled straps, a shoulder sling that stands up and a copper mug tied to one strap. Real spiral at both ends. Three rolls on a frame are ORRA-0393, a pressed bale ORRA-1393.
* **ORRA-0894_NailTote_SixCells**: Nail box with six compartments and a middle board with a hand hole, 0.40 x 0.25 m, 0.24 m high: wire nails, brass screws, bolts, ring bolts, washers and staples are modelled pieces, a small hammer lies in two rings on the side. The tool carrier with the long tools is ORRA-0394.
* **ORRA-0895_BeltPouch_Notebook**: Leather pouch for the belt, 0.18 m wide, 0.16 m high, with a small front pocket closed by a brass stud, a notebook with pencil on the side and its belt lying in a coil. The shoulder satchel is ORRA-0395, the post panniers ORRA-1395.
* **ORRA-0896_SurveyCase_OpenLid**: Weatherproof hand case, 0.38 x 0.24 m, 0.13 m high closed, modelled with its lid open: leather cord as a seal, felt bed with a brass level (telescope and spirit level), a compass, three marking pins and an oil pot; an empty sheet in the lid. Air screw on the side, two toggle latches. The canvas case is ORRA-0396, the big one ORRA-1396.
* **ORRA-0897_VialRack_SixSamples**: Wooden carrier with six corked glass tubes, 0.35 x 0.08 m, 0.23 m high: sand in bands, seeds, a green sprig, a tower shell, four stones, and a pressed algae sample under wax. Blank labels. The glass is a separate translucent slot (M_BM_LampGlass): use the fallback mesh for it, not Nanite. The single jar is ORRA-0397, the large one ORRA-1397.
* **ORRA-0898_PocketCabinet_TwentyStones**: Pocket box of stones that opens like a book, 0.30 x 0.15 m closed, 7 cm thick: two trays with ten cells each, twenty modelled samples from the mineral atlas, blank labels, the rear tray on a wire stay, a folding lens in a leather cover in front. The workshop tray is ORRA-0398, the core trays ORRA-1398.
* **ORRA-0899_ClothBolts_StrapPair**: Two flat bolts of cloth, striped and slate blue, wound round boards, with two buckled straps and a carrying handle: 0.68 x 0.22 m, 0.20 m high. The layers are modelled and show at the ends. The wrapped roll is ORRA-0399, the sailcloth freight ORRA-1399.
* **ORRA-0900_PartsTub_WireTags**: Green sheet-iron tub with a wire bail, 0.43 x 0.29 m, 0.19 m high (0.42 m with the bail), filled with salvaged fittings: a stop valve with a red wheel, two pipe elbows, two gears, a spring, bolts and washers, four blank tags on strings. The parts are fixed. The wooden bin is ORRA-0400, the large skip ORRA-1400.
* **ORRA-1381_CratePallet_RopeNet**: Twelve nailed crates (the form of ORRA-0381, simplified) stacked on a 1.20 x 0.80 m pallet and tied down under a rope net, 1.23 m high. One mesh; the crates cannot be taken off. The pallet has fork openings on both long sides.
* **ORRA-1382_MachineCrate_ChainSling**: Crate for a machine, 2.5 x 1.46 m, 1.73 m high on three skids 2.7 m long: braced frames with iron edges, four bolted lifting lugs with a chain sling laid down on the lid, an inspection hatch that stands ajar (dark behind it, no inside). Marks: ring over waves, keep upright, keep dry.
* **ORRA-1383_BulkBin_DropSide**: Empty slatted bin for loose freight, 1.60 x 1.10 m, 1.05 m high: the upper half of the front (-Y) hangs folded down on iron hinges, crane rings on the four posts, skids for a pallet truck. The collision is hollow. For fruit, fish boxes or salvage.
* **ORRA-1384_BurstFreightCrate_Field**: Remains of one freight crate (the size of ORRA-0382) on 3.4 x 2.2 m: the skid base with packing straw, one corner that still stands 1.1 m high, one side that fell outwards in one piece, one that leans on the corner, torn boards, an iron strap that sprang off, nails and splinters. Collision only on the base, the corner and the leaning side.
* **ORRA-1385_CaskPyramid_SixOnDunnage**: Six full casks of about 230 litres stacked three, two, one on timber dunnage with wedges and two lashing straps: 2.36 m wide, 0.93 m deep, 1.93 m high. One mesh; do not take single casks out. The single cask is ORRA-0385.
* **ORRA-1386_CageTank_BottomValve**: Transport tank of about 1,100 litres: green painted staves with six bolted iron bands in an angle-iron cage on timber skids, 1.38 x 1.26 m, 1.63 m high. Screw hatch, vent, level glass, and a bottom valve with a capped flange on -Y (Unreal: +Y); four lifting lugs. The valve does not turn. The small supply keg is ORRA-0886.
* **ORRA-1387_BrineVat_LiftingBeam**: Open vat of about 1,000 litres, 1.48 m wide at the rim, 0.87 m high, 1.76 m across the iron trunnions; empty with a damp patch on the bottom, drain bung on -Y. A green lifting beam with two hooks and a ring lies across the rim. The collision is hollow. For brine, dye or fish.
* **ORRA-1388_JarFreight_StrawCrate**: Open freight crate, 1.38 x 0.96 m, 0.80 m high with its load: six lidded storage jars bedded in straw, glazed green, red clay and cream; the crate lid leans on the +X end. The jars are fixed in the mesh. The single stacking jar is ORRA-0388, the hand carrier ORRA-0888.
* **ORRA-1389_AmphoraRack_TwelvePlaces**: Timber rack for sea freight, 2.29 x 0.97 m, with twelve places: eleven amphorae of about 25 litres, toes in a lattice, shoulders between dividers; one place is empty. Total height 1.18 m. The storage amphora is ORRA-0389, the hand amphora in a net ORRA-0889.
* **ORRA-1390_FreightHamper_OnWheels**: Rolling wicker hamper for laundry, sailcloth or post, 1.18 x 0.78 m, 0.82 m high: woven panels in a willow frame on an oiled timber base with four castors, plaited rim, canvas lining turned over the rim, folded and loose cloth inside. The castors do not turn. The basket is ORRA-0390, the pack basket ORRA-0890.
* **ORRA-1391_BulkSack_FourLoops**: Bulk sack of heavy canvas, about 0.8 cubic metres, 1.05 m wide, filled, on a pallet of 1.10 x 1.02 m: gathered spout with drawcord, four sewn lifting loops, stitched seams, our cargo mark and a blank docket. Top of the loops at 1.23 m. The hand sack is ORRA-0391, the float pouch ORRA-0891.
* **ORRA-1392_PanelFreight_AFrame**: Transport frame for flat freight, 2.10 x 1.04 m, 1.49 m high: a wrapped panel of 1.92 x 1.36 m leans on the front (-Y), a waxed one of 1.30 x 1.06 m on the back, with straps, padded corners and red wax seals without a sign. For doors, window glass or pictures. The parcel is ORRA-0392, the letter bundle ORRA-0892.
* **ORRA-1393_BlanketBale_IronBands**: Pressed bale of nine folded blankets between two boards, 1.20 x 0.79 m, 0.92 m high, held by two riveted iron bands and two rope lashings, on two skids. The hand roll is ORRA-0393, the bed roll with a sling ORRA-0893.
* **ORRA-1394_SiteToolCart_TwoWheels**: Two-wheeled site cart for tools, 1.63 m long with the handles, 0.93 m wide: rack with two shovels, a spade, a pick, a sledge hammer and a crowbar; hand tools, rope and wedges in the open box, a lantern at the handle end. The wheels do not turn and the tools are fixed. The hand caddy is ORRA-0394, the nail tote ORRA-0894.
* **ORRA-1395_PostPanniers_OnSaddleFrame**: Pair of leather post panniers, each 0.56 x 0.46 x 0.21 m, hung over a wooden saddle trestle 0.78 m long: two buckled straps and a blank brass plate on each bag, two broad yokes over the ridge, a rolled waxed rain cover on top. The trestle is part of the mesh. The satchel is ORRA-0395, the belt pouch ORRA-0895.
* **ORRA-1396_ExpeditionCase_PressureValve**: Weatherproof case for an expedition: green sheet iron with pressed ribs and riveted corners, 1.52 x 0.80 m, 0.85 m high, on oiled skids that leave room for a lifting strap; sealing strip in the joint, five brass toggles, four end handles, a pressure valve and a dampness gauge without letters. Closed, no inside. The equipment case is ORRA-0396, the open survey case ORRA-0896.
* **ORRA-1397_GreatJar_TransportCage**: Specimen jar of 0.54 m diameter and 0.84 m height with a sea plant on its stone, wet sand below, brass lid clamped with an iron bar; the oiled timber cage with leather pads is 0.77 x 0.71 m, 1.05 m high, with rope handles. No water mesh inside. The glass is a separate translucent slot (M_BM_LampGlass): use the fallback mesh for it, not Nanite. The jar is ORRA-0397, the tube carrier ORRA-0897.
* **ORRA-1398_CoreTrays_FiveHigh**: Five wooden core trays stacked on two runners, 1.18 x 0.44 m, 0.51 m high. The top tray shows five rows of drill cores in limestone, dark slate, red clay and ochre with one wooden marker block; the lower four are closed volumes with a false floor under the tray above. Do not take the stack apart. The mineral tray is ORRA-0398, the pocket cabinet ORRA-0898.
* **ORRA-1399_SailclothRolls_ThreeOnSkid**: Three rolls of sailcloth on a timber skid, 2.51 m long over the wooden cores, 0.84 m wide, 0.76 m high: plain canvas, waxed canvas and striped awning cloth with real spirals at the ends, tied with rope, chocked and strapped down. The supply roll is ORRA-0399, the strapped bolts ORRA-0899.
* **ORRA-1400_SalvageSkip_LiftingLugs**: Sheet-iron skip with sloping ends, 2.25 x 1.37 m at the rim, 1.67 m across the lugs, 1.13 m high, four lifting lugs for a crane: filled with salvaged pipes, a flanged elbow, a gear, hand wheels, a stop valve, a piece of grating, angle iron and a chain, four blank tags. Solid collision, the parts are fixed. The bin is ORRA-0400, the hand tub ORRA-0900.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_MineralAtlas | 0.48 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PaperPlain | 0.6 | 1024 px |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WetClay | 0.5 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_WoolCheck | 1.0 | 1024 px |  |
| M_BM_WrapPaper | 0.5 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 16 passed clean, 24 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0881_PostBox_SlidingLid: texel_density: M_BM_RopeFibre: 3x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-0885_ShoulderKeg_BrassTap: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-0886_SupplyKeg_ScrewLid: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-0889_HandAmphora_RopeNet: texel_density: M_BM_RopeFibre: 4.77x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-0891_FloatPouch_BrassEyelets: texel_density: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies
* ORRA-0892_LetterBundle_WaxSeals: texel_density: M_BM_RopeFibre: 5.77x the density its 0.125 m tile implies
* ORRA-0893_BedRoll_ShoulderSling: texel_density: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-0894_NailTote_SixCells: uv_area: 250 of 14548 triangles (1.72%) have no UV area
* ORRA-0894_NailTote_SixCells: texel_density: M_BM_BrassAged: 8.89x the density its 0.5 m tile implies
* ORRA-0895_BeltPouch_Notebook: texel_density: M_BM_LeatherTan: 2.58x the density its 0.5 m tile implies; M_BM_LeatherTan_Dark: 2.6x the density its 0.5 m tile implies; M_BM_RopeFibre: 7.29x the density its 0.125 m tile implies
* ORRA-0899_ClothBolts_StrapPair: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-0900_PartsTub_WireTags: texel_density: M_BM_NoticePaper: 0.179x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1381_CratePallet_RopeNet: texel_density: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1385_CaskPyramid_SixOnDunnage: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1388_JarFreight_StrawCrate: texel_density: M_BM_RopeFibre: 4.02x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1389_AmphoraRack_TwelvePlaces: texel_density: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1390_FreightHamper_OnWheels: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1391_BulkSack_FourLoops: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-1393_BlanketBale_IronBands: texel_density: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1394_SiteToolCart_TwoWheels: uv_area: 160 of 19924 triangles (0.80%) have no UV area
* ORRA-1394_SiteToolCart_TwoWheels: texel_density: M_BM_RopeFibre: 2.17x the density its 0.125 m tile implies
* ORRA-1395_PostPanniers_OnSaddleFrame: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1397_GreatJar_TransportCage: texel_density: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1398_CoreTrays_FiveHigh: texel_density: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies
* ORRA-1399_SailclothRolls_ThreeOnSkid: texel_density: M_BM_RopeFibre: 2.95x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1400_SalvageSkip_LiftingLugs: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** (`0896`, `0897`, `0898`, `1386`, `1397`) uses the clear pane material: Translucent or Masked, whichever the project uses for windows. Nanite does not take translucent slots: let these meshes use the fallback, or split the glass off.
* **Wet patches** (`1387`, `1397`): the red channel of the vertex colour holds the wetness.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the finished meshes in use;
paving, walls, tables and shelves in them are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Changed texture
`T_BM_PineRaw_*` (raw pine) is new in this batch: the old saw marks were perfectly regular and looked like corduroy in close-ups. Name, size and colours are the same. The same files now stand in Batches 014, 015, 024, 025, 026, 028 and 038; use this version in Unreal.

## Decisions for the project
* **Cargo mark:** the ring over two waves is our own mark from Batch_014 and stands for nobody. The two other signs mean keep upright and keep dry.
* **Labels, tags, letters and dockets are blank** or show plain wavy lines, never readable text.
* **The gauge** on `1396` has marks but no numbers.

## Known weak points
* Nothing here has been seen in Unreal.
* **Loads are fixed.** Crates, casks, jars, tools and salvaged parts belong to the mesh and cannot be taken out one by one. Use the single pieces of Batch_014 where the player should pick something up.
* **Nothing moves:** lids, flaps, valves, wheels and hooks are modelled in one pose.
* **Cloth, ropes and chains are stiff.**
* **Hollow pieces** (`0887`, `1383`, `1387`) have hollow collision made of several hulls; most others are solid boxes.
* **Heavy pieces:** the hamper `1390`, the machine crate `1382` and the net load `1381` have many small parts. Use Nanite, or a reduced LOD for distance.
