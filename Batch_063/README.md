# Batch_063 - Containers: opened for display, partly used, repaired for the road

Catalog rows **ORRA-1881 to 1900** (variant V4, open or accessible), **ORRA-2381 to 2400** (V5, used or partly emptied) and **ORRA-2881 to 2900** (V6, weathered and repaired for transport):
60 assets, 60 meshes. They continue `ORRA-0381` to `0400` (Batch_014) and the carryable and freight versions (Batch_039).

None is a recoloured copy of an earlier piece. The three groups show the same kinds of container at three points of their life:
* **V4, open:** the lid is off, the front lies down, the content is laid out so that a player can read it at a glance.
* **V5, in use:** half of the goods are gone, something lies beside it, something is tipped, opened or turned to another use.
* **V6, old and mended:** new boards beside grey ones, tin patches, rivets, rope where iron was lost. Each repair is made so that it could hold.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor**, z = 0, in the middle of the container: all crates, casks, sacks, racks and trolleys. The better side looks to -Y in Blender (Unreal: +Y).
* **On a table or counter:** centre of the underside of the piece. The table "Pivot" column below says which.
* Loose things beside a container (a lid, a tool, a torn board) are part of its mesh and lie on the same plane. On a sloping street sink the piece a little or choose one without loose parts (`1882`, `1887`, `2881`, `2885`, `2887`, `2891`, `2895`, `2896`).

## What each row is
| Row | Open (V4) | In use (V5) | Mended (V6) |
|---|---|---|---|
| 81 Small crate | front lies down, lamp glasses in straw | pried open, half the jars gone | tin corners, two new slats, roped shut |
| 82 Shipping crate | one side off, green pump inside | half unpacked, jars out | on rollers, tin patch, new end |
| 83 Open crate | three on their side as a shelf | upturned as a lunch table | new end, held by twisted wire |
| 84 Crate debris | boards sorted, tin of nails | chopped to kindling | being glued together again |
| 85 Wooden barrel | cut open, single staves shown | tilted for the last litres | rope for lost hoops, on a sledge |
| 86 Banded barrel | door in the front, shelves | biscuits, half eaten | tin patches, on a sack truck |
| 87 Open barrel | eight tools in it | the last pickles | tarred, on a carrying pole |
| 88 Stacking jars | tilted on a step rack | one tipped, lentils out | riveted, in a slatted box |
| 89 Amphora | tipped in a pouring stand | in a sand box, with a dipper | riveted, on a back frame |
| 90 Woven basket | fitted hamper, plates in the lid | coiled basket, last candles | leather foot, fresh rods |
| 91 Canvas sack | open on a tripod, rope coils | slumped, beans spilled | sea bag, seven patches |
| 92 Sealed parcel | rack with seven parcels | opened, paper torn | splints, new seals |
| 93 Blanket bundle | cradle with six rolls | strap loose, one taken | between boards, patched tarp |
| 94 Tool caddy | four trays fold out | turned into a paint caddy | branch for a handle |
| 95 Leather satchel | open, books and papers | sunk back, sheets out | rope strap, toggle |
| 96 Equipment case | two doors, instruments | dressings, partly used | dented, lid lashed |
| 97 Specimen jar | step with five jars | opened, shell drawn | cracked, held by wire |
| 98 Mineral tray | case with a raised lid | half sorted | two trays roped together |
| 99 Fabric roll | three rolls on spindles | the last length, cut | patched sail, on a pole |
| 100 Salvaged parts | four tilted bins | picked over, front out | four odd wheels |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1881_DropFrontCrate_LampGlasses | primary | 0.73 x 0.73 x 0.74 | one-off | 19,058 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1882_OpenSideCrate_GreenPump | primary | 2.44 x 1.48 x 1.22 | one-off | 29,160 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1883_CrateShelf_ThreeOnSide | primary | 1.27 x 0.36 x 0.86 | one-off | 9,648 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1884_SortedBoards_NailTin | primary | 1.71 x 0.88 x 0.12 | one-off | 13,474 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1885_CutawayCask_StavesShown | primary | 1.24 x 1.04 x 0.97 | one-off | 13,418 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1886_DoorBarrel_HarborStore | primary | 0.71 x 1.03 x 1.16 | one-off | 39,768 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1887_ToolBarrel_EightHandles | primary | 1.07 x 1.29 x 1.65 | one-off | 12,880 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1888_TiltedJars_StepRack | primary | 1.15 x 0.8 x 0.92 | one-off | 27,906 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1889_PouringStand_TippedAmphora | primary | 0.72 x 0.98 x 1.12 | one-off | 9,776 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1890_FittedHamper_PlatesInLid | primary | 0.8 x 0.61 x 0.77 | one-off | 52,590 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1891_TripodSack_RopeCoils | primary | 0.75 x 0.79 x 1 | one-off | 29,886 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1892_ParcelRack_SevenParcels | primary | 0.99 x 0.38 x 0.58 | one-off | 17,002 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1893_BlanketCradle_SixRolls | primary | 1.2 x 0.52 x 0.95 | one-off | 24,206 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1894_FoldOutCaddy_FourTrays | primary | 0.73 x 0.78 x 0.46 | one-off | 23,360 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1895_OpenSatchel_BooksPapers | primary | 0.55 x 0.39 x 0.29 | one-off | 25,976 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1896_InstrumentCase_TwoDoors | primary | 0.71 x 0.49 x 0.69 | one-off | 16,352 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1897_SpecimenStep_FiveJars | primary | 0.62 x 0.32 x 0.35 | one-off | 25,374 | 3 | centre of the base, resting on a table |
| ORRA-1898_MineralCase_RaisedLid | primary | 0.8 x 0.64 x 0.52 | one-off | 10,022 | 2 | centre of the base, resting on a table |
| ORRA-1899_SpindleStand_ThreeRolls | primary | 1.32 x 0.54 x 1.33 | one-off | 22,560 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1900_TiltedBins_SalvagedParts | primary | 1.15 x 0.63 x 0.99 | one-off | 39,948 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2381_PriedCrate_HalfStraw | primary | 1.03 x 0.69 x 0.37 | one-off | 16,830 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2382_HalfUnpackedCrate_JarsOut | primary | 2.45 x 1.71 x 1.13 | one-off | 66,580 | 7 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2383_LunchCrate_Upturned | primary | 0.69 x 0.97 x 0.6 | one-off | 12,162 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2384_KindlingBlock_CrateBoards | primary | 1.25 x 1.01 x 0.53 | one-off | 10,530 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2385_DripCask_LastLitres | primary | 0.6 x 0.84 x 0.66 | one-off | 8,466 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2386_BiscuitBarrel_HalfEaten | primary | 0.92 x 0.98 x 0.75 | one-off | 56,346 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2387_BrineTub_LastPickles | primary | 1.08 x 0.89 x 0.64 | one-off | 11,652 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2388_WinterJars_OneTipped | primary | 0.93 x 0.82 x 0.63 | one-off | 13,614 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2389_SandBoxAmphora_Dipper | primary | 0.56 x 0.76 x 0.9 | one-off | 8,880 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2390_CoiledBasket_LastCandles | primary | 0.44 x 0.64 x 0.32 | one-off | 51,296 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2391_SlumpedSack_BeansSpilled | primary | 0.69 x 0.6 x 0.43 | one-off | 13,672 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2392_OpenedParcel_TornPaper | primary | 0.72 x 0.73 x 0.09 | one-off | 21,504 | 1 | centre at the underside, for a table or the floor |
| ORRA-2393_OpenedBundle_OneTaken | primary | 0.95 x 1.57 x 0.21 | one-off | 25,782 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2394_PaintCaddy_FourPots | primary | 0.51 x 0.39 x 0.34 | one-off | 18,908 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2395_SlouchedSatchel_SheetsOut | primary | 0.76 x 0.47 x 0.25 | one-off | 12,564 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2396_DressingCase_PartlyUsed | primary | 0.44 x 0.64 x 0.41 | one-off | 31,452 | 2 | centre of the base, resting on a table |
| ORRA-2397_OpenedSpecimen_ShellDrawing | primary | 0.65 x 0.31 x 0.17 | one-off | 20,416 | 1 | centre of the base, resting on a table |
| ORRA-2398_SortingTray_HalfFilled | primary | 0.87 x 0.57 x 0.15 | one-off | 11,350 | 2 | centre of the base, resting on a table |
| ORRA-2399_ThinRoll_CutOffcuts | primary | 1.36 x 0.65 x 0.07 | one-off | 16,078 | 1 | centre of the roll at the underside, for a counter or a floor |
| ORRA-2400_PickedSalvageBin_FrontOut | primary | 0.98 x 0.84 x 0.41 | one-off | 11,484 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2881_TinCornerCrate_Roped | primary | 0.54 x 0.38 x 0.37 | one-off | 6,406 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2882_RollerCrate_TinPatch | primary | 2.41 x 1.39 x 1.21 | one-off | 23,800 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2883_WiredCrate_NewEnd | primary | 0.67 x 0.41 x 0.24 | one-off | 7,146 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2884_RebuiltCrate_CordClamp | primary | 0.94 x 0.8 x 0.29 | one-off | 11,060 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2885_SledgeCask_RopeHoops | primary | 1.65 x 0.53 x 0.7 | one-off | 22,812 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2886_TruckBarrel_TinPatches | primary | 0.57 x 0.76 x 1.27 | one-off | 20,476 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2887_PoleTub_TarredCover | primary | 1.7 x 0.5 x 0.51 | one-off | 17,398 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2888_RivetedJars_SlattedBox | primary | 0.67 x 0.47 x 0.39 | one-off | 13,518 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2889_FrameAmphora_RivetedShoulder | primary | 0.39 x 0.53 x 0.98 | one-off | 19,614 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2890_MendedPannier_LeatherFoot | primary | 0.62 x 0.43 x 0.47 | one-off | 40,958 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2891_SeaBag_SevenPatches | primary | 0.36 x 0.39 x 0.81 | one-off | 39,566 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2892_SplintParcel_NewSeals | primary | 0.45 x 0.42 x 0.11 | one-off | 7,228 | 1 | centre of the base, resting on a table |
| ORRA-2893_BoardBale_PatchedTarp | primary | 0.84 x 0.51 x 0.5 | one-off | 22,946 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2894_BranchCaddy_ToolsInUse | primary | 0.63 x 0.26 x 0.34 | one-off | 12,562 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2895_RopeSatchel_ToggleFlap | primary | 0.46 x 0.37 x 0.3 | one-off | 18,096 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2896_DentedCase_LashedLid | primary | 0.55 x 0.42 x 0.32 | one-off | 31,548 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2897_WiredJar_PaddedBox | primary | 0.31 x 0.22 x 0.29 | one-off | 14,022 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2898_LashedTrays_SlattedLid | primary | 0.51 x 0.36 x 0.24 | one-off | 17,720 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2899_PoleRoll_PatchedSail | primary | 2.07 x 0.27 x 0.27 | one-off | 32,164 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2900_PartsBin_FourOddWheels | primary | 1.05 x 0.72 x 0.91 | one-off | 27,296 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-1881_DropFrontCrate_LampGlasses**: Crate that opens like a shop shelf: the front drops down on leather hinges, the lid leans back. Thirteen glass lamp chimneys stand in fifteen cells on straw, two brass burners lie on the front board.
* **ORRA-1882_OpenSideCrate_GreenPump**: Freight crate opened for inspection: one long side has been unbolted and leans at the corner, so the green pump inside can be seen: casing with bolted inlet, outlet flange, shaft, bearing and fly wheel on two bearers, wedged with chocks and straw. Crowbar and three bolts lie in front. Collision is one closed box round the crate.
* **ORRA-1883_CrateShelf_ThreeOnSide**: Three empty slatted crates laid on their sides and stacked as an open shelf, two of weathered boards, one of new pine; a green cloth on the top. The crates are really empty: things can be set into them. Inner height 0.40 m, depth 0.30 m.
* **ORRA-1884_SortedBoards_NailTin**: A split crate taken apart for reuse: fourteen sound boards stacked on two bearers, seven broken ones beside them, four iron corners, a tin with straightened nails and the drawn ones that still wait on the ground. Hammer, block and crowbar.
* **ORRA-1885_CutawayCask_StavesShown**: Cooper's show piece: an oak cask of about 230 litres with five of its twenty-two staves left out, so that the thickness of the wood, the heads in their grooves and the lines of old fillings can be seen. Two staves lean beside it, a spare hoop, mallet and driver lie in front. Every stave is a body of its own.
* **ORRA-1886_DoorBarrel_HarborStore**: Emergency store on the quay in the form of a barrel: green staves, five iron bands, and a door of six staves that swings on three pins. On three floors tins with coloured labels, two coils of line, a lamp, a blanket and a bottle. The door does not move by itself, it is part of the mesh.
* **ORRA-1887_ToolBarrel_EightHandles**: Open barrel used as a stand for long tools in front of a ship chandler's shop: two brooms, a spade, a shovel, two short oars and two boat hooks lean on its rim. Every handle reaches the bottom of the barrel. The upper hull covers the bundle of tools roughly.
* **ORRA-1888_TiltedJars_StepRack**: Stacking jars as a shop display: eight open jars lie tilted on two sloping shelves so that one can see into them and reach in: wheat, lentils, two kinds of beans, peas, flour, a dark dried herb and one empty. Their lids, whose rings carry the next jar in a stack, are piled up in front. Slates with pictures, wooden scoop.
* **ORRA-1889_PouringStand_TippedAmphora**: Clay amphora in an iron pouring stand: ring and two straps hold it, two pins let it tip, a cord keeps it from turning over. It is tipped for pouring and a thin stream of water runs into a glazed bowl on a stone. The stream uses the still-water material; hide that part when nobody pours. A copper cup stands by.
* **ORRA-1890_FittedHamper_PlatesInLid**: Supply basket packed for a day outside: the lid stands open and holds three plates and cutlery under leather straps, inside lie a loaf, a cheese, two bottles, three mugs, a jar of plums and fruit on a checked cloth. Woven from single willow rods. 0.70 x 0.48 m, 0.28 m high closed.
* **ORRA-1891_TripodSack_RopeCoils**: Canvas sack hung in an iron ring between three legs, its mouth turned down over the ring, so that it can be filled and emptied with one hand. Three coils of line lie on top. Opening 0.45 m wide at 0.85 m height.
* **ORRA-1892_ParcelRack_SevenParcels**: Rack with eight slots for flat parcels ready for collection; seven are filled, one is free. The parcels stand on edge, each with its own size, paper, cord and a blank label at the front. Brass rods part the slots.
* **ORRA-1893_BlanketCradle_SixRolls**: Cradle for rolled blankets: six rolls lie in two hollows on wooden rails, two cords each, and one blanket hangs unrolled over the top rail so that its size and pattern can be judged. 1.20 m wide over the top rail.
* **ORRA-1894_FoldOutCaddy_FourTrays**: Tool caddy that opens to both sides: four trays swing out on flat iron links and leave the main box free. Chisels, files, pliers, brush, nails, bolts and thread in the trays; saw, plane, mallet and a rag below. 0.73 x 0.78 m open. The links are part of the mesh and do not move.
* **ORRA-1895_OpenSatchel_BooksPapers**: Leather satchel standing open: the flap is thrown back, two books and a scarf inside, rolled papers and three pencils in the front pocket, the strap laid out before it. 0.36 x 0.19 x 0.27 m. All papers and book covers are blank.
* **ORRA-1896_InstrumentCase_TwoDoors**: Weatherproof case standing upright with both doors open, a small measuring station: air-pressure gauge, second dial, thermometer, telescope and compass, three shallow drawers, dividers and a log book strapped into the doors. Waxed cloth outside, green felt inside, brass corners. 0.50 x 0.26 x 0.65 m closed.
* **ORRA-1897_SpecimenStep_FiveJars**: Stepped stand with five glass jars for a school window: spiral shells, sand in five layers, feathers, minerals and cones. Turned lids of varnished wood and brass, blank labels. 0.62 m wide. For a table or a shelf.
* **ORRA-1898_MineralCase_RaisedLid**: Sloping show case for minerals: twenty-seven samples and one free place in twenty-eight cells with blank labels, the glazed lid raised on a brass stay, a hand lens in front. 0.80 x 0.50 m. For a counter or table; the lid does not move.
* **ORRA-1899_SpindleStand_ThreeRolls**: Stand for cloth sold by the length: three rolls, striped, checked and plain green, turn on wooden spindles, one above and behind the other, each with a loose end to feel. Shears and a wooden measure on the lower board. 1.32 m wide, 1.33 m high.
* **ORRA-1900_TiltedBins_SalvagedParts**: Sales stand for salvaged parts: four pine bins tilted towards the customer hold gear wheels, valves with painted hand wheels, copper pipe elbows and springs; every bin has a coloured blank tag. 1.16 m wide, 0.98 m high.
* **ORRA-2381_PriedCrate_HalfStraw**: Small crate pried open in a hurry: one lid board still nailed on, one lying loose across it with bent nails, one on the ground. A hollow in the straw shows how many jars are gone; four are left inside, two stand in front beside the crowbar.
* **ORRA-2382_HalfUnpackedCrate_JarsOut**: Freight crate half unpacked: the upper three boards of the front are off and lie before it, the lid leans on one end. Three jars still stand in the straw, two are out, a wide hollow shows where the others were. The crate is open: the player can look in and reach in.
* **ORRA-2383_LunchCrate_Upturned**: Empty crate turned upside down as a table for a break: bread with two cut pieces, a wedge of cheese, an apple, a knife, a bottle and a mug of tea half drunk on a checked cloth; a filled sack in front is the seat.
* **ORRA-2384_KindlingBlock_CrateBoards**: What was left of a crate is being split for the stove: hatchet in the block, loose sticks on a heap, one bundle tied, boards still waiting behind, drawn nails kept to one side. Block 0.32 m high.
* **ORRA-2385_DripCask_LastLitres**: Small cask on its cradle, tipped forward by 7 degrees so that the last litres run out: two drops hang between the brass tap and the jug under it. Bung and copper cup lie beside it. 0.70 m long, 0.50 m in diameter.
* **ORRA-2386_BiscuitBarrel_HalfEaten**: Supply barrel with ship's biscuit, half eaten: the staves are open at the top, one can look down on the loose round biscuits and a wooden scoop. The lid leans against the side, four biscuits lie on paper in front. 0.74 m high; the level inside is at 0.38 m.
* **ORRA-2387_BrineTub_LastPickles**: Open tub with the last eleven pickles in brine, well below the rim. Wooden tongs and a dish with one pickle lie on the board across the tub, the lid leans at the side and the washed stone that pressed the pickles down lies in front. 0.68 m in diameter, 0.52 m high.
* **ORRA-2388_WinterJars_OneTipped**: Storage jars at the end of the winter: one half full of salt with a wooden scoop, two empty ones stacked with their lids on, the last laid on its side with a few grains before its mouth. The jars use the same stacking ring as the rack of ORRA-1888.
* **ORRA-2389_SandBoxAmphora_Dipper**: Clay amphora with a pointed foot, set leaning into a box of coarse sand that keeps its water cool; stopper on a cord, copper dipper with a long handle beside it. Box 0.56 x 0.56 m.
* **ORRA-2390_CoiledBasket_LastCandles**: Coiled straw basket for candles, nearly empty: six are left inside, two of them burnt short, two lie in front beside a brass candle dish with a stub. The lid leans behind it. Built from seventeen coils that are bound row to row. 0.33 m in diameter, 0.28 m high.
* **ORRA-2391_SlumpedSack_BeansSpilled**: Jute sack half used: the empty upper part has sunk down and lies folded over, white beans fill it to 0.29 m; a small heap and single beans have been spilled at the foot. Copper scoop inside, the tie cord on the ground.
* **ORRA-2392_OpenedParcel_TornPaper**: Parcel opened at last: torn wrapping spread out with its fold marks, cut cord and small shears, and in the pasteboard box a folded shirt, crumpled paper and a small picture; a letter lies beside it. Writing on the letter is only strokes.
* **ORRA-2393_OpenedBundle_OneTaken**: Cargo bundle of blankets opened on arrival: three are still folded on the waxed cover, one strap closed and one undone; the fourth has been taken out and lies in folds in front.
* **ORRA-2394_PaintCaddy_FourPots**: Old tool caddy that now belongs to the painter: four open paint pots with runs down their sides, brushes, a rag and splashes on wood and ground. Red, blue, green and ochre are the paints of the town kit.
* **ORRA-2395_SlouchedSatchel_SheetsOut**: Worn satchel of pale leather, sunk back on itself after a long day, the strap torn off at one end; written sheets, a pencil, a pen stick and an ink pot lie round it. Writing is only strokes.
* **ORRA-2396_DressingCase_PartlyUsed**: Field case with dressings, partly used: rolled bandages, folded gauze, small bottles, a tin with its lid off, scissors and tweezers in compartments; one bandage has been unrolled in front. Clean goods, no blood, no sign on the lid.
* **ORRA-2397_OpenedSpecimen_ShellDrawing**: Specimen jar opened for a drawing lesson: the largest shell lies on a sheet with a pencil drawing and a scale of strokes, two smaller ones are left in the glass; stopper, tweezers, hand lens and pencil beside it.
* **ORRA-2398_SortingTray_HalfFilled**: Mineral tray half sorted: fourteen samples in their cells with blank labels, ten cells still empty, the rest in an open canvas bag and loose beside it, with geologist's hammer and brush.
* **ORRA-2399_ThinRoll_CutOffcuts**: Roll of ochre cloth at its end: three thin turns round the paper tube, the last length spread out and cut in a step, with shears, a wooden measure, chalk and three offcuts.
* **ORRA-2400_PickedSalvageBin_FrontOut**: Salvage bin after the morning rush: the front board has been lifted out and lies before it, a few gear wheels, a valve, a spring, a pipe and an elbow are left on the bottom among torn-off tags; a green wheel leans at the side. The bin is open for the player to look into.
* **ORRA-2881_TinCornerCrate_Roped**: Closed crate after many journeys: greyed boards, two new slats, tin corners top and bottom, a nailed splint over a crack; the lid no longer holds its nails and is roped shut. One ring-over-waves mark is still readable.
* **ORRA-2882_RollerCrate_TinPatch**: Large crate being moved on rollers: three wooden rollers under its runners, a fourth laid ready at the back, a wedge and a drag rope at the front. One new board, one end of newer timber, a tin patch, two old iron bands. Give the rope and the loose roller their own copies only if the crate is to be animated.
* **ORRA-2883_WiredCrate_NewEnd**: Open crate with one complete new end and a new rope handle; two double turns of twisted wire hold the old sides together, the top board of the other end is torn off short. Empty and hollow, so goods can be placed in it.
* **ORRA-2884_RebuiltCrate_CordClamp**: A broken crate on its way back to use: new runners and corner posts, splints over the cracks, the second front board just glued and held by a twisted cord and a screw clamp; the boards that are still needed lie sorted and tied in front, with glue pot, mallet and pegs.
* **ORRA-2885_SledgeCask_RopeHoops**: Cask on a hand sledge: three staves are new; where hoops were lost, tarred rope has been laid on tightly and twisted up with a peg. Chocks and two ropes hold it on the sledge, the runners have iron soles. +X is the direction of travel.
* **ORRA-2886_TruckBarrel_TinPatches**: Patched barrel parked on a sack truck: two tin patches nailed over pitch, three new staves, old and newer hoops, a leather strap round its middle. The truck stands on its foot plate and wheels, handles at 1.25 m. To tilt it, turn the whole piece about the axle, 13.5 cm above the ground.
* **ORRA-2887_PoleTub_TarredCover**: Open tub for two carriers: tarred staves, two of them new, rope in place of the lost upper hoop, a tarred cover tied over the rim and a pole through the two raised ear staves. The tub is hollow with a real bottom; the cover sheet hides it.
* **ORRA-2888_RivetedJars_SlattedBox**: Two storage jars that were broken and riveted together again with bent brass wire, bedded in straw in a slatted carrying box. One has its own stacking lid, the other a wooden one tied down with cord.
* **ORRA-2889_FrameAmphora_RivetedShoulder**: Amphora with a riveted shoulder, carried upright on a back frame: straw sleeve, rope ring for its pointed foot, two ropes round the body and one at the neck. The frame stands on four feet; its shoulder straps, one replaced by canvas, hang at the back (+Y).
* **ORRA-2890_MendedPannier_LeatherFoot**: Travel basket that has been mended three times: a leather bottom sewn round the foot, fresh peeled rods woven over a hole in front, a board lid with straps in place of the lost wicker one; one handle is rope. Closed; the basket behind it is hollow.
* **ORRA-2891_SeaBag_SevenPatches**: Sea bag that has seen many voyages: seven patches from old sails and shirts, a darned tear, a leather foot sewn on, a rope collar and a rope to carry it on the shoulder. Closed and full.
* **ORRA-2892_SplintParcel_NewSeals**: Parcel that tore on the way and was made fit to travel again: a corner pasted over with other paper, two layers of blank labels, new wax seals, wooden splints above and below tied with cord. Writing is only strokes.
* **ORRA-2893_BoardBale_PatchedTarp**: Bale of six blankets for a rough journey: wrapped in an old tarred tarpaulin with three patches, pressed between boards by three ropes with a twisting peg; the folded ends show at both sides.
* **ORRA-2894_BranchCaddy_ToolsInUse**: Tool caddy kept in use: one end board, one side and a splint are new, an oak branch with its bark on has become the handle, held by lashings and two wooden pins. Hammer, chisel, pliers, wire, a tin of bolts and a cord spool inside.
* **ORRA-2895_RopeSatchel_ToggleFlap**: Satchel that has been kept alive with whatever was at hand: rope for the lost strap, a rope loop and a wooden toggle for the lost buckle, a pale patch and a sewn-up cut in the flap, leather corners. Closed; the bag under the flap is hollow.
* **ORRA-2896_DentedCase_LashedLid**: Painted sheet-iron case with the dents of many journeys: one toggle latch still works, the other is gone and two ropes hold the lid instead; tin patch on top, tarred rope for the handle. The keep-dry mark is our own (drop under a roof).
* **ORRA-2897_WiredJar_PaddedBox**: Collection jar that cracked and was not thrown away: copper wire holds the glass together, old linen pads it in a small carrying box. Inside, three dried seed heads and a feather. The crack is drawn by thin pale lines on the glass.
* **ORRA-2898_LashedTrays_SlattedLid**: Two sample trays made into one carrying load: stacked, roped under a slatted lid so that the fifteen upper samples, bedded in straw, can still be seen; new walls and dividers where the old ones broke. The lower tray is closed all round and empty of samples.
* **ORRA-2899_PoleRoll_PatchedSail**: Bolt of slate-blue cloth on a pine carrying pole for two people: wrapped in an old red-brown sail with five patches, tied three times, laid on two notched blocks so that it stays dry. The pole is 2.06 m long.
* **ORRA-2900_PartsBin_FourOddWheels**: Parts bin that has been rebuilt from its own contents: four different wheels, each on an axle at its own height so that the box stands level, a sheet from another machine for the lost front board, a push bar on bent pipes. Gear wheels, valves, elbows, springs and two pipes inside, blank tags on the front.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BarkPale_Cork | 1.0 | 1024 px | 0.86 x 0.62 x 0.42, everywhere |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrumb | 0.25 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CheeseAtlas | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_FlourHeap | 0.4 | 512 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_SlateBlue | 0.5 | 1024 px | 0.3 x 0.43 x 0.56, everywhere |
| M_BM_GlazedCream_White | 0.5 | 1024 px | 1.22 x 1.26 x 1.32, everywhere |
| M_BM_GrainHeap | 0.2 | 1024 px |  |
| M_BM_GrainHeap_Dark | 0.2 | 1024 px | 0.5 x 0.34 x 0.3, everywhere |
| M_BM_GrainHeap_Green | 0.2 | 1024 px | 0.62 x 0.92 x 0.52, everywhere |
| M_BM_GrainHeap_Red | 0.2 | 1024 px | 1.05 x 0.52 x 0.36, everywhere |
| M_BM_GrainHeap_White | 0.2 | 1024 px | 1.42 x 1.62 x 1.95, everywhere |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_IronPaintRusted | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LeatherTan_Raw | 0.5 | 1024 px | 1.75 x 1.75 x 1.7, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenOat_Washed | 1.0 | 1024 px | 1.1 x 1.14 x 1.18, everywhere |
| M_BM_MineralAtlas | 0.48 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_NoticePaper_Buff | 0.6 | 1024 px | 1.16 x 0.98 x 0.7, everywhere |
| M_BM_NoticePaper_Rose | 0.6 | 1024 px | 1.18 x 0.82 x 0.72, everywhere |
| M_BM_NoticePaper_Sage | 0.6 | 1024 px | 0.8 x 0.98 x 0.82, everywhere |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedCoast | 0.6 | 1024 px |  |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RailIron | 0.5 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedBlue | 0.125 | 512 px | 0.3 x 0.46 x 0.62, everywhere |
| M_BM_RopeFibre_DyedOchre | 0.125 | 512 px | 1.3 x 0.82 x 0.3, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_RopeFibre_Tarred | 0.125 | 512 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_Tarred | 1.0 | 1024 px | 0.17 x 0.16 x 0.155, everywhere |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SandDry | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Charred | 2.0 | 2048 px | 0.17 x 0.15 x 0.145, everywhere |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_TimberWeathered_Tarred | 2.0 | 2048 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WillowRod_Peeled | 0.25 | 512 px | 1.55 x 1.42 x 1.16, everywhere |
| M_BM_WoolCheck | 1.0 | 1024 px |  |
| M_BM_WoolKnit | 0.24 | 1024 px |  |
| M_BM_WoolKnit_Clay | 0.24 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_WoolKnit_Sage | 0.24 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_WoolKnit_Slate | 0.24 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_WrapPaper | 0.5 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 14 passed clean, 46 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1881_DropFrontCrate_LampGlasses: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1884_SortedBoards_NailTin: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1885_CutawayCask_StavesShown: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1886_DoorBarrel_HarborStore: texel_density: M_BM_RopeFibre: 2.79x the density its 0.125 m tile implies
* ORRA-1887_ToolBarrel_EightHandles: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1889_PouringStand_TippedAmphora: texel_density: M_BM_RopeFibre: 3.26x the density its 0.125 m tile implies
* ORRA-1890_FittedHamper_PlatesInLid: texel_density: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.08x the density its 1.0 m tile implies
* ORRA-1891_TripodSack_RopeCoils: texel_density: M_BM_RopeFibre: 2.62x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1892_ParcelRack_SevenParcels: texel_density: M_BM_RopeFibre: 5.29x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1893_BlanketCradle_SixRolls: texel_density: M_BM_RopeFibre: 3.59x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-1894_FoldOutCaddy_FourTrays: texel_density: M_BM_DyedClothAtlas: 5.72x the density its 1.0 m tile implies
* ORRA-1897_SpecimenStep_FiveJars: texel_density: M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1897_SpecimenStep_FiveJars: degenerate_triangles: 4 of 25374 triangles have (near) zero area
* ORRA-1899_SpindleStand_ThreeRolls: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-1900_TiltedBins_SalvagedParts: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Sage: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Rose: 0.18x the density its 0.6 m tile implies
* ORRA-2383_LunchCrate_Upturned: texel_density: M_BM_FoodSkins: 2.61x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies
* ORRA-2384_KindlingBlock_CrateBoards: texel_density: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies
* ORRA-2385_DripCask_LastLitres: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2386_BiscuitBarrel_HalfEaten: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2387_BrineTub_LastPickles: texel_density: M_BM_FoodSkins: 2.95x the density its 1.0 m tile implies
* ORRA-2389_SandBoxAmphora_Dipper: texel_density: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies
* ORRA-2391_SlumpedSack_BeansSpilled: texel_density: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies
* ORRA-2392_OpenedParcel_TornPaper: texel_density: M_BM_PaintedCoast: 8.28x the density its 0.6 m tile implies; M_BM_RopeFibre: 5.16x the density its 0.125 m tile implies
* ORRA-2393_OpenedBundle_OneTaken: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2394_PaintCaddy_FourPots: texel_density: M_BM_RopeFibre: 3.99x the density its 0.125 m tile implies
* ORRA-2397_OpenedSpecimen_ShellDrawing: degenerate_triangles: 4 of 20416 triangles have (near) zero area
* ORRA-2397_OpenedSpecimen_ShellDrawing: normals: 0 zero-length/non-finite, 1.02% of corners oppose their face
* ORRA-2399_ThinRoll_CutOffcuts: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2400_PickedSalvageBin_FrontOut: texel_density: M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2881_TinCornerCrate_Roped: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies
* ORRA-2883_WiredCrate_NewEnd: texel_density: M_BM_RopeFibre: 3.65x the density its 0.125 m tile implies
* ORRA-2884_RebuiltCrate_CordClamp: texel_density: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies
* ORRA-2885_SledgeCask_RopeHoops: texel_density: M_BM_RopeFibre: 2.92x the density its 0.125 m tile implies
* ORRA-2886_TruckBarrel_TinPatches: texel_density: M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2887_PoleTub_TarredCover: texel_density: M_BM_RopeFibre: 4.12x the density its 0.125 m tile implies
* ORRA-2888_RivetedJars_SlattedBox: texel_density: M_BM_RopeFibre: 4.48x the density its 0.125 m tile implies
* ORRA-2889_FrameAmphora_RivetedShoulder: texel_density: M_BM_RopeFibre: 3.1x the density its 0.125 m tile implies
* ORRA-2890_MendedPannier_LeatherFoot: texel_density: M_BM_RopeFibre: 2.38x the density its 0.125 m tile implies
* ORRA-2891_SeaBag_SevenPatches: texel_density: M_BM_RopeFibre: 2.77x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.179x the density its 0.6 m tile implies
* ORRA-2892_SplintParcel_NewSeals: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-2893_BoardBale_PatchedTarp: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-2894_BranchCaddy_ToolsInUse: texel_density: M_BM_TimberWeathered_Replaced: 2x the density its 2.0 m tile implies; M_BM_RopeFibre: 4.21x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 4.17x the density its 1.0 m tile implies
* ORRA-2895_RopeSatchel_ToggleFlap: texel_density: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies
* ORRA-2896_DentedCase_LashedLid: texel_density: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies
* ORRA-2897_WiredJar_PaddedBox: texel_density: M_BM_RopeFibre: 3.06x the density its 0.125 m tile implies
* ORRA-2898_LashedTrays_SlattedLid: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-2899_PoleRoll_PatchedSail: texel_density: M_BM_RopeFibre: 3.2x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies
* ORRA-2900_PartsBin_FourOddWheels: texel_density: M_BM_RopeFibre: 3.96x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Sage: 0.18x the density its 0.6 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water and brine** (`1889`, `2385` and `2387`) use `M_BM_WaterFilm` or the project's own still-water material.
* **Light:** the lantern in the barrel cupboard `1886` has a small glowing flame (`M_BM_LampGlow`, emissive); give it a dark material if the store should be unlit. The candles of `2390` are not lit.
* Slots ending in `_Replaced`, `_Silver`, `_Tarred`, `_Buff`, `_Sage`, `_Rose` and similar are tints of one texture set each; a material instance with another colour is enough.
* `M_BM_SandDry` is new in this batch: dry coarse sand, one tile covers 1 m, usable for other boxes and floors too.

## Using them
* **Before and after:** exchange `1881` for `2381`, `1886` for `2386`, `1898` for `2398` and so on when time passes in the game. The outlines differ; see the size column.
* **A harbour corner** needs only a few of them: one V4 piece that invites a look, two or three V5 or V6 pieces beside closed crates of Batches 014 and 039.
* **Room for more:** the crate `2883` is hollow and empty, the bin `2400` holds only a few parts. Goods of other batches can be put into both.
* **Marks on crates** are our own: ring over two waves, two arrows for upright, a drop under a roof for keep dry. Labels and tags are blank or carry strokes only. No real script, no real shipping sign.
* `2396` is a case with dressings: clean goods only, no blood, no cross or other real medical sign.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, paving and tables are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 46 files carry a notice (texture finer or coarser than the nominal tile on a small part (45), degenerate triangles (2), normals (1)). Results per piece are in `validation/`.
* **Direction of the faces:** all 60 meshes face outward (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Lids, doors, wheels, taps and folding trays are posed and part of one mesh. The wheels of `2886` and `2900` are round and on real axles, but they must be split off before they can turn.
* **Goods cannot be picked up one by one.** They are part of the mesh of their container.
* **Triangles:** `2382` has 66,580, `2386` 54,346, `1890` 52,590 and `2390` 51,296; all others are below 41,000. The heavy ones are meant for Nanite.
* **Collision is simple.** Boxes and round hulls follow the container, not the loose tools, boards and straw beside it; those can be walked through.
* **Repeats are noticed.** The same tipped jar or torn board twice in one view gives the copy away: use each V5 piece once per place, or turn it.
* **Straw is a closed, bumpy sheet with single stalks on it.** Good from standing height, simple from a hand's width.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1885_CutawayCask_StavesShown`, `1886_DoorBarrel_HarborStore`, `2386_BiscuitBarrel_HalfEaten`, `2885_SledgeCask_RopeHoops` and `2886_TruckBarrel_TinPatches`: a thin loose tongue inside the staves closes the joints of 2 mm, so no light comes through. Origin, size, connection points, collision and material names are unchanged.
* `2383_LunchCrate_Upturned`: the neck of the tied sack is closed. Origin, size, connection points, collision and material names are unchanged.
