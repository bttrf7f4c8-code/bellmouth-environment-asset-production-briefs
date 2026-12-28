# Batch_057 - Kitchen, bakery and dining: in use, washed and worn

Catalog rows **ORRA-1781 to 1800** (variant V4, in-use arrangement), **ORRA-2281 to 2300** (V5, washed and well-maintained finish) and **ORRA-2781 to 2800** (V6, heat- and wear-affected older form):
60 assets, 60 meshes. They continue the kitchen set `ORRA-0281` to `0300` (Batch_010) and its cottage and bakery versions (Batch_028).

None is a recoloured copy of an earlier piece. Each group shows one moment in the life of a kitchen:
* **V4, in the middle of the work:** a pot on the range with its lid tipped back, dough on the table, supper on the plates, washing-up in the tub. The things lying about belong to one job each.
* **V5, in the evening, washed and put away:** enamel, white tiles, scrubbed pale wood, polished copper and brass, everything in rows. Other shapes than V4, not the same furniture without the food.
* **V6, old and mended:** hollows where people knead and cut, burnt rings, cracks held by straps, cramps, keys and staples, odd legs and spliced handles. Every repair answers a break that can be seen.

The set follows the project owner's kitchen picture: dark green cast iron with brass, copper pans on a rail, cream paint, white and blue-grey tiles, scrubbed wood.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing furniture:** on the floor, z = 0. The front looks to -Y in Blender (Unreal: +Y).
* **Against a wall:** back at y = 0: ranges, hearths, counters, worktops, larders, sinks. `1785` and `1797` fill a corner: both walls start at the pivot. As built they stand in the right-hand corner of a room (seen from inside); for the left-hand corner turn them by 90 degrees (Unreal: -90).
* **Free in the room:** `1784`, `1799`, `2299`, `2799`, and the ovens `1782`, `2282`, `2782`, which stand in a yard and can be seen from all sides.
* **On a table, a counter or a shelf:** centre of the base. This holds for all boards, pins, pots, kettles, mortars, bowls, plates and spoons.
* **Hanging:** `1789` hangs from two ceiling hooks, z = 0 is the ceiling. `2287`, `2289`, `2789` and `2798` hang on a wall; heights are in the notes of each piece.

## Heights that belong together
Table tops 0.75 to 0.76 m, worktops and counters 0.86 to 0.90 m, hot plates 0.80 to 0.87 m, seats 0.45 m, sink rims 0.84 to 0.88 m. Small pieces of all three groups stand on any of these tops.

## Food and dishes
Food, dishes and tools on the V4 pieces are **part of the mesh**. For things the player can take, use the single pieces of Batch_010, 013, 028 and 038.

## Sizes
| Row | In use (V4) | Washed (V5) | Worn (V6) |
|---|---|---|---|
| 81 Range | green, stew on, lid tipped back, 1.12 m | cream enamel, brass rail, 1.36 m | strapped top, one foot of bricks, 1.06 m |
| 82 Bread oven | clay dome, fire lit | limewashed cube, tiled roof | rubble drum, iron hoops, no fire |
| 83 Hearth | crane with kettle, breads on a trivet | white tiles, brass fender, not lit | odd tiles, charred lintel, iron post |
| 84 Prep counter | baker's table, loaves in linen, 1.75 m | drawers, tin top, tray slots, 1.50 m | hollow top, scarfed leg, 1.58 m |
| 85 Stone worktop | corner, fish and roots | white honed stone on tiles, 1.40 m | broken slab, iron band, 1.46 m |
| 86 Kneading board | pie being made | drying in its stand | split, four butterfly keys |
| 87 Rolling pin | on a sheet of dough | three pins in a wall cradle | bound with cord, whittled grip |
| 88 Bread | six long loaves in a basket | four tiers of a cooling rack | ash breads on a burnt peel |
| 89 Hanging rack | ladder on ropes | two brass rails, seven pans | charred beam with nails |
| 90 Pot with lid | stew, lid pushed aside | oval enamel casserole | riveted patch, wooden lid |
| 91 Kettle | tea warmer with two cups | goose neck | tin spout, dents |
| 92 Mortar | square, green paste | white, on a foot | cracked, iron hoop |
| 93 Mixing bowl | batter, tilted in a straw ring | five nested bowls | five staples, holds onions |
| 94 Plate | fish supper | six plates in a stand | four staples, on a wire stand |
| 95 Spoon | on its rest, with jam | set of three in brass and steel | worn slant, spliced handle |
| 96 Cutting board | cheese, pears, figs | four boards in a rack | hollow, tied with wire |
| 97 Larder | corner, doors open, 1.98 m | glazed doors, 2.10 m | patched door, cloth, 1.74 m |
| 98 Spice rack | round stand, one jar open | three steps, eighteen tins | crate boards, odd jars |
| 99 Dining table | laid for six, two benches | scrubbed, benches on top | burnt rings, three odd seats |
| 100 Washing basin | two tubs on a stand | white trough on iron legs | stone sink, lead patch |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1781_DinnerRange_LidUp | primary | 1.56 x 0.83 x 2.3 | one-off | 26,728 | 7 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-1782_GardenOven_FireLit | primary | 1.65 x 1.78 x 1.98 | one-off | 30,128 | 9 | centre of the stone table on the ground; the mouth looks to -Y |
| ORRA-1783_CraneHearth_PotOverFire | primary | 1.72 x 0.86 x 1.59 | one-off | 24,492 | 7 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-1784_BakerTable_ProofingCloth | primary | 1.75 x 0.86 x 1.14 | one-off | 42,958 | 7 | centre on the floor; the baker stands at -Y |
| ORRA-1785_CornerTop_Preserving | primary | 1.8 x 1.39 x 1.2 | one-off | 24,632 | 8 | in the room corner on the floor: one wall at y = 0 (behind), one at x = 0 (right); the room is to -X and -Y |
| ORRA-1786_PieBoard_CutPastry | primary | 0.8 x 0.55 x 0.09 | one-off | 7,196 | 2 | centre of the base, resting on a table |
| ORRA-1787_PinOnDough | primary | 0.63 x 0.4 x 0.07 | one-off | 8,700 | 3 | under the middle of the barrel, resting on the table; the dough lies towards -Y |
| ORRA-1788_LoafBasket_ClothLined | primary | 0.52 x 0.43 x 0.53 | one-off | 31,808 | 4 | centre of the base, on the floor or a counter |
| ORRA-1789_LadderRack_OnRopes | primary | 1.64 x 0.57 x 1.14 | one-off | 51,010 | 4 | on the ceiling (z = 0) between the two hooks; everything hangs down |
| ORRA-1790_StewPot_LidAside | primary | 0.4 x 0.41 x 0.37 | one-off | 5,612 | 3 | centre of the base, resting on a table |
| ORRA-1791_TeaKettle_OnWarmer | primary | 0.41 x 0.39 x 0.28 | one-off | 8,128 | 4 | centre of the base, resting on a table |
| ORRA-1792_HerbMortar_Square | primary | 0.4 x 0.35 x 0.24 | one-off | 5,742 | 4 | centre of the base, resting on a table |
| ORRA-1793_BatterRing_WhiskAndEggs | primary | 0.43 x 0.3 x 0.28 | one-off | 9,582 | 4 | centre of the base, resting on a table |
| ORRA-1794_SupperPlate_FishAndGreens | primary | 0.3 x 0.3 x 0.04 | one-off | 5,580 | 2 | centre of the base, resting on a table |
| ORRA-1795_SpoonRest_SauceDrip | primary | 0.31 x 0.11 x 0.03 | one-off | 2,366 | 2 | centre of the rest, on the table; the grip of the spoon points to +X |
| ORRA-1796_CheeseBoard_KnifeAndRind | primary | 0.59 x 0.32 x 0.13 | one-off | 5,604 | 3 | centre of the base, resting on a table |
| ORRA-1797_CornerLarder_OpenDoors | primary | 1.14 x 1.09 x 1.98 | one-off | 50,428 | 3 | in the room corner on the floor: one wall at y = 0 (behind), one at x = 0 (right); the room is to -X and -Y |
| ORRA-1798_SpiceWheel_Turning | primary | 0.3 x 0.45 x 0.36 | one-off | 16,046 | 4 | centre of the foot, resting on a table; two jars stand in front (-Y) |
| ORRA-1799_SupperTable_LaidForSix | primary | 1.98 x 1.62 x 1.1 | one-off | 45,744 | 7 | centre on the floor; the table runs along X |
| ORRA-1800_DishStand_TwoTubs | primary | 1.3 x 0.6 x 1.02 | one-off | 27,984 | 9 | against the wall (y = 0), middle, on the floor; the front looks to -Y (Unreal: +Y) |
| ORRA-2281_BrightRange_BrassRail | primary | 1.5 x 0.75 x 2.32 | one-off | 27,850 | 6 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2282_CubeOven_PantileRoof | primary | 1.73 x 1.83 x 2.63 | one-off | 21,156 | 7 | centre on the ground; the oven door looks to -Y |
| ORRA-2283_TiledFender_WaveRoundel | primary | 1.62 x 0.75 x 1.45 | one-off | 19,196 | 9 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2284_ScrubbedCounter_TinTop | primary | 1.51 x 0.64 x 1.16 | one-off | 27,550 | 2 | centre on the floor; the drawers look to -Y, the back stands against a wall at +Y or free |
| ORRA-2285_HonedTop_DrainGrooves | primary | 1.4 x 0.67 x 1.12 | one-off | 27,726 | 2 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2286_BoardStand_Drying | primary | 0.62 x 0.26 x 0.47 | one-off | 2,736 | 3 | centre of the base, resting on a table |
| ORRA-2287_PinCradle_ThreePins | primary | 0.6 x 0.12 x 0.36 | one-off | 3,476 | 4 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the board; hang it about 1.30 m above the floor |
| ORRA-2288_CoolingTower_FourTiers | primary | 0.56 x 0.38 x 0.7 | one-off | 25,528 | 1 | centre of the base, resting on a table |
| ORRA-2289_CopperRail_SevenPans | primary | 1.65 x 0.12 x 0.6 | one-off | 15,512 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), 0.16 m below the lower rail; hang it with the upper rail about 1.80 m above the floor |
| ORRA-2290_EnamelCasserole_Oval | primary | 0.42 x 0.25 x 0.2 | one-off | 3,864 | 3 | centre of the base, resting on a table |
| ORRA-2291_GooseKettle_SideGrip | primary | 0.36 x 0.18 x 0.24 | one-off | 4,996 | 4 | centre of the bottom; the spout points to -X, the grip to +X |
| ORRA-2292_FootedMortar_White | primary | 0.23 x 0.19 x 0.2 | one-off | 5,188 | 3 | centre of the base, resting on a table |
| ORRA-2293_NestedBowls_FiveSizes | primary | 0.48 x 0.33 x 0.17 | one-off | 11,616 | 3 | centre of the nest, resting on a table |
| ORRA-2294_PlateStand_SixPlates | primary | 0.33 x 0.26 x 0.27 | one-off | 13,736 | 2 | centre of the base, resting on a table |
| ORRA-2295_ServerSet_PiercedAndLadle | primary | 0.37 x 0.17 x 0.05 | one-off | 6,464 | 2 | centre of the cloth, on the table; the bowls point to +X |
| ORRA-2296_BoardsRack_FourBoards | primary | 0.31 x 0.35 x 0.35 | one-off | 2,664 | 2 | centre of the base, resting on a table |
| ORRA-2297_GlazedLarder_InOrder | primary | 0.99 x 0.47 x 2.1 | one-off | 65,252 | 2 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2298_TinSteps_EighteenTins | primary | 0.59 x 0.35 x 0.29 | one-off | 12,632 | 3 | centre of the base, resting on a table |
| ORRA-2299_ScrubbedTable_BenchesUp | primary | 2.2 x 0.84 x 1.21 | one-off | 10,324 | 11 | centre on the floor; the table runs along X |
| ORRA-2300_PorcelainSink_CastLegs | primary | 1.1 x 0.57 x 1.38 | one-off | 16,588 | 4 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2781_StrappedRange_BrickFoot | primary | 1.11 x 0.65 x 2.28 | one-off | 14,772 | 7 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2782_BandedOven_RubbleDrum | primary | 1.89 x 2.07 x 1.39 | one-off | 24,204 | 5 | centre of the stone drum on the ground; the mouth looks to -Y |
| ORRA-2783_ProppedHearth_OddTiles | primary | 1.9 x 0.84 x 1.69 | one-off | 25,364 | 7 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2784_HollowedCounter_CrateDrawer | primary | 1.59 x 0.74 x 0.94 | one-off | 14,658 | 7 | centre on the floor; the drawers look to -Y |
| ORRA-2785_TiedSlab_IronBand | primary | 1.48 x 0.62 x 1.04 | one-off | 15,592 | 6 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2786_KeyedBoard_BurntRings | primary | 0.68 x 0.46 x 0.08 | one-off | 4,660 | 2 | centre of the base, resting on a table |
| ORRA-2787_BoundPin_WhittledPeg | primary | 0.54 x 0.15 x 0.07 | one-off | 6,868 | 2 | centre of the cloth, on the table; the pin lies along X |
| ORRA-2788_AshBreads_BurntPeel | primary | 0.84 x 0.37 x 0.12 | one-off | 5,509 | 3 | on the table, middle of the blade; the broken handle points to -X |
| ORRA-2789_NailBeam_PatchedPans | primary | 1.7 x 0.31 x 0.72 | one-off | 13,952 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), 0.62 m below the middle of the beam; hang it with the beam about 1.85 m above the floor |
| ORRA-2790_RivetedPot_BoardLid | primary | 0.32 x 0.32 x 0.39 | one-off | 7,400 | 3 | centre of the base, resting on a table |
| ORRA-2791_TinSpoutKettle_Dented | primary | 0.31 x 0.21 x 0.28 | one-off | 7,438 | 4 | centre of the bottom; the spout points to -X |
| ORRA-2792_HoopedMortar_ScrewLock | primary | 0.23 x 0.24 x 0.24 | one-off | 5,894 | 3 | centre of the base, resting on a table |
| ORRA-2793_StapledBowl_Onions | primary | 0.3 x 0.3 x 0.1 | one-off | 4,596 | 2 | centre of the base, resting on a table |
| ORRA-2794_StapledPlate_OnWireStand | primary | 0.26 x 0.13 x 0.27 | one-off | 10,432 | 2 | on the table under the stand; the face of the plate looks to -Y |
| ORRA-2795_WornSpoon_SplicedHandle | primary | 0.44 x 0.11 x 0.04 | one-off | 3,348 | 2 | on the table, middle of the slate; the bowl of the spoon points to +X |
| ORRA-2796_HollowedBoard_WireLoops | primary | 0.44 x 0.28 x 0.05 | one-off | 7,946 | 2 | centre of the base, resting on a table |
| ORRA-2797_PatchedLarder_ClothDoor | primary | 1.08 x 0.54 x 1.98 | one-off | 23,668 | 4 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-2798_CrateRack_OddJars | primary | 0.63 x 0.14 x 0.64 | one-off | 18,132 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the rack; hang it about 1.25 m above the floor |
| ORRA-2799_RingedTable_OddSeats | primary | 1.93 x 1.65 x 0.97 | one-off | 24,566 | 9 | centre on the floor; the table runs along X |
| ORRA-2800_ProppedSink_LeadPatch | primary | 1.06 x 0.59 x 1.21 | one-off | 12,396 | 5 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-1781_DinnerRange_LidUp**: Green glazed range while dinner is cooking: the lid of the left hot plate is tipped back, a copper pot of stew with dumplings stands on it, a kettle lid keeps warm on the right one. The fire door is open and glows, a towel dries on the brass rail, a coal scuttle stands beside. 1.12 m wide without the scuttle, hot plates at 0.87 m, flue to 2.30 m. Doors and lids are fixed in the mesh. The plain household range is ORRA-0281.
* **ORRA-1782_GardenOven_FireLit**: Garden oven with the fire lit: whitewashed clay dome on a stone table, brick arch, loaves baking in front of the embers, two more cooling on a wire grid, a peel leaning on the table, split logs below. 1.62 x 1.56 m, baking floor at 0.88 m, chimney 1.88 m. The dome is hollow. Flames and embers are the emissive slot. The brick oven of the houses is ORRA-0282, the shared one ORRA-1282.
* **ORRA-1783_CraneHearth_PotOverFire**: Cooking hearth while the kettle boils: an iron crane swings the kettle out over the fire, three flat breads toast on a trivet, jugs warm on the shelf. Checked tiles in cream and slate blue on brick, 1.56 m wide, shelf at 1.36 m, opening 1.00 x 0.98 m, hearth stone 0.86 m deep. The crane is fixed in the mesh. It stands in front of the wall and needs a chimney or a hood above. The parlour fireplace is ORRA-0283.
* **ORRA-1784_BakerTable_ProofingCloth**: Baker's table in the middle of the work: a big dough, four weighed pieces, five long loaves proving in the folds of a linen cloth, a brass beam scale with dough against a weight, flour, rolling pin and scraper; a flour sack, two crocks and a basket of onions below. 1.75 x 0.82 m, top at 0.88 m. Everything is one mesh. The tidy counter with drawers is ORRA-0284.
* **ORRA-1785_CornerTop_Preserving**: Stone worktop for a room corner while dinner is prepared: 1.80 m along one wall, 1.35 m along the other, 0.60 m deep, top at 0.90 m, on brick piers with a tiled upstand. Two fish on a board with a filleting knife, one in a bowl of water; sliced roots, onions and turnips on the short leg; crocks on the shelf. One mesh, the bowl of water uses the water slot. The straight top on three piers is ORRA-0285.
* **ORRA-1786_PieBoard_CutPastry**: Pastry board while a plum pie is made, 80 x 54 cm with breadboard ends on two feet: a rolled-out sheet of dough with round bites from the cutter, four rounds, a clay dish lined with dough and filled with plums, a steel ring cutter and a brass crimping wheel. ORRA-0286 is the plain board with a lip.
* **ORRA-1787_PinOnDough**: Ribbed rolling pin at work, 63 cm long over the grips: it takes up a thin sheet of dough that lies floured on the table. The ribs run along the barrel. Dough and flour are part of the mesh. ORRA-0287 is the plain pin.
* **ORRA-1788_LoafBasket_ClothLined**: Willow basket on the way home from the bakery, 0.52 m high with the handle: six long loaves stand in it, three round ones lie in front on a striped cloth. All breads differ in shape. ORRA-0288 is the stack on a board.
* **ORRA-1789_LadderRack_OnRopes**: Old ladder that serves as a pot rack, 1.60 m long, hung with ropes from two ceiling hooks: four pans and two ladles on S-hooks, four bunches of herbs drying, a plait of garlic, a basket of onions on the rungs. The lowest part hangs 1.12 m below the ceiling, so it needs a ceiling of about 3 m where people walk under it, or a place over a table. ORRA-0289 is the wall rack.
* **ORRA-1790_StewPot_LidAside**: Stew pot on the table, 30 cm wide, about eight litres: lid pushed half aside, a copper ladle in a thick stew of roots and greens, a wooden trivet below. Contents, lid and ladle are part of the mesh. ORRA-0290 is the closed pot on three feet.
* **ORRA-1791_TeaKettle_OnWarmer**: Tea tray in use, 39 cm across: a small copper kettle keeps warm over a spirit burner with a flame (emissive slot), two filled cups on saucers, a sugar pot. 28 cm high over the bail. All one mesh. ORRA-0291 is the big kettle for the range.
* **ORRA-1792_HerbMortar_Square**: Square stone mortar with four lugs, 24 cm across and 13.5 cm high, while a green herb paste is pounded: pestle standing in the paste, garlic, peeled cloves, a small bowl of salt and a few stems beside it. One mesh, all in one place. ORRA-0292 is the round mortar.
* **ORRA-1793_BatterRing_WhiskAndEggs**: Mixing bowl at work, 31 cm wide: it leans in a ring of straw rope so that the batter collects on one side and the whisk reaches it. Yellow batter stays level in the tilted bowl; three eggs and two empty shells lie beside it. ORRA-0293 is the bowl alone.
* **ORRA-1794_SupperPlate_FishAndGreens**: Supper is served: a white plate of 30 cm with two blue-green lines, a whole fried fish, potatoes, carrots, greens and two slices of quince, fork and knife on the rim. ORRA-0294 is the empty serving plate.
* **ORRA-1795_SpoonRest_SauceDrip**: Cooking spoon on its rest: a carved spoon of 27 cm with red plum jam in the bowl lies on a leaf-shaped dish of slate-blue glaze, with a few drips. The rest measures 15 x 10 cm. ORRA-0295 is the serving spoon alone.
* **ORRA-1796_CheeseBoard_KnifeAndRind**: Cheese board with company: a slab with bark on both long edges, 58 x 29 cm, a cut wheel of washed cheese with its wedge, a small grey cheese with its piece, two pears, three figs and a knife. ORRA-0296 is the plain cutting board.
* **ORRA-1797_CornerLarder_OpenDoors**: Corner larder in use: 0.80 m along both walls and 1.98 m high, cream painted, both upper doors wide open, one lower door ajar. Inside bread, cheese, preserves in glass, a bowl of apples, plates, bowls, eggs, flour and crocks, about forty things in all. Doors and contents are fixed in the mesh. ORRA-0297 is the straight pantry.
* **ORRA-1798_SpiceWheel_Turning**: Turning spice stand on the table while someone seasons: two round trays with brass rails, 30 cm across and 36 cm high, fifteen glass jars with different powders and seeds. Two jars have been taken out, one is open, with its lid, a small brass spoon and a little heap of spilled ochre spice. The trays do not turn in the mesh. ORRA-0298 hangs on the wall.
* **ORRA-1799_SupperTable_LaidForSix**: Trestle table laid for supper for six, 1.95 x 0.86 m, 0.75 m high, with two benches: plates, soup bowls, cups and spoons at every place, one bowl still empty, a soup pot with ladle, bread basket, jug and two burning candles on a red runner. The benches are part of the mesh and leave 0.05 m to the table edge; seat 0.45 m. The free-standing long table is ORRA-0299.
* **ORRA-1800_DishStand_TwoTubs**: Washing-up in a house without a sink: wooden stand 1.30 x 0.56 m, top at 0.74 m, a white enamel tub with suds and three plates in it, a tin tub for rinsing with two cups, five plates dripping in a rack, a full bucket, soap, brush and towel. The water uses the water slot. ORRA-0300 is the stone basin on the wall.
* **ORRA-2281_BrightRange_BrassRail**: Range that is polished every evening: cream enamel doors with brass frames, four ring plates, two ovens with thermometer dials, a brass rail on three sides, tiled back and a warming shelf at 1.30 m with three jugs. 1.36 m wide without the rail (1.49 m with it), top at 0.84 m, flue to 2.32 m. The copper kettle is part of the mesh. ORRA-0281 is the plain range, ORRA-1281 the one for a bakery.
* **ORRA-2282_CubeOven_PantileRoof**: Bread oven of a careful household: a limewashed cube of 1.46 x 1.50 m under a small pantile roof, double iron door with brass rings and a stone sill at 0.98 m, a neat pile of birch logs in the arched store below, a limewashed chimney with a cover slab to 2.58 m. The door is closed and there is no baking chamber behind it. ORRA-0282 is the brick oven, ORRA-1781 the clay dome with the fire lit.
* **ORRA-2283_TiledFender_WaveRoundel**: Hearth in its Sunday state: white and slate-blue glazed tiles, a green roundel with three waves, an arched iron insert with a brass rim, coal laid but not lit, a polished brass fender and a stand with poker, brush and shovel. 1.42 m wide, shelf at 1.16 m, hearth stone 0.73 m deep. There is no hole in the wall behind it. ORRA-0283 is the plain surround, ORRA-1783 the cooking hearth.
* **ORRA-2284_ScrubbedCounter_TinTop**: Scrubbed bakery counter, 1.50 x 0.62 m, top at 0.88 m: pale boards on the left, a nailed tin top on the right for pastry, four drawers with blank enamel labels and brass pulls, bowls and crocks on two shelves, trays and boards in upright slots. ORRA-0284 is the first counter with a flour bin, ORRA-1784 the table in full use.
* **ORRA-2285_HonedTop_DrainGrooves**: Honed white worktop, 1.40 x 0.62 m, 0.90 m high, on a body of white tiles with a slate-blue row: eight drain grooves with a raised edge on the right, a scrubbed cupboard door, a brass rail with two clean towels. The grooves are dark strips flush with the surface, not cut in. ORRA-0285 stands on open piers, ORRA-1785 fills a corner.
* **ORRA-2286_BoardStand_Drying**: Scrubbed kneading board, 62 x 44 cm, drying upright in its stand after the washing-up; scraper and flour brush hang from two brass pegs at the back. ORRA-0286 is the board that hooks over a table edge.
* **ORRA-2287_PinCradle_ThreePins**: Wall cradle with three rolling pins: a beech one with grips, a white glazed one for butter pastry and a slim one without grips. 0.60 x 0.36 m, washed and dry. ORRA-0287 is a single pin, ORRA-1287 the heavy roller on its own cradle.
* **ORRA-2288_CoolingTower_FourTiers**: Cooling rack of wire with brass knobs, 54 x 36 x 70 cm, four tiers in order: two plaited rings on top, three tin loaves, eight rolls, two long plaits. All breads are separate shapes in one mesh. ORRA-0288 is the stack on a board, ORRA-1788 the basket.
* **ORRA-2289_CopperRail_SevenPans**: Polished copper on two brass rails, 1.62 m long: seven pans falling in size from 26 to 12 cm on S-hooks, five lids behind the lower rail. ORRA-0289 is the iron wall rack, ORRA-1789 the ladder on ropes.
* **ORRA-2290_EnamelCasserole_Oval**: Oval casserole in slate-blue enamel with a white rim and a brass knob, 41 cm over the handles, 24 cm deep front to back, 20 cm high, about four litres; washed and dry. ORRA-0290 is the black pot on three feet, ORRA-1790 the stew pot in use.
* **ORRA-2291_GooseKettle_SideGrip**: Polished pouring kettle, 24 cm high, 1.4 litres, with a thin swan-neck spout and a dark side grip: for a fine, even stream over tea or herbs. ORRA-0291 is the round one with a bail, ORRA-1791 the small one on its warmer.
* **ORRA-2292_FootedMortar_White**: Footed mortar of white stone, 19 cm wide and 17 cm high, washed and set on a folded cloth with the pestle across its rim. ORRA-0292 is the round grey mortar, ORRA-1792 the square one in use.
* **ORRA-2293_NestedBowls_FiveSizes**: Set of five mixing bowls, white with two slate-blue rings: four stand nested, 33 to 18 cm wide, the smallest dries upside down beside them. ORRA-0293 is the ribbed bowl, ORRA-1793 the one with batter.
* **ORRA-2294_PlateStand_SixPlates**: Plate stand of scrubbed dowels with four dinner plates (26 cm) and two dessert plates (22 cm), white and cream with blue-green lines, washed and dry. 32 x 26 x 28 cm. ORRA-0294 is a single plate, ORRA-1794 the plate with supper.
* **ORRA-2295_ServerSet_PiercedAndLadle**: Serving set after polishing: a pierced spoon, a solid spoon and a small ladle, 28 to 30 cm long, side by side on a folded cloth. The holes of the pierced spoon are dark discs, not cut through. ORRA-0295 is the wooden serving spoon, ORRA-1795 the cooking spoon on its rest.
* **ORRA-2296_BoardsRack_FourBoards**: Rack with four scrubbed cutting boards: one with a round top, a round one with a grip, one glued from light and dark strips, a thin one. 32 x 35 x 34 cm. The finger hole is a dark disc, not cut through. ORRA-0296 is the single board, ORRA-1796 the one with cheese.
* **ORRA-2297_GlazedLarder_InOrder**: Narrow dark green larder with glazed upper doors, 0.92 x 0.44 m, 2.10 m high: plates by size, bowls, cups, jugs and crocks each on their own shelf, a scrubbed counter board at 0.89 m. The doors are closed; the glass is a separate slot. ORRA-0297 is the wide pantry, ORRA-1797 the corner larder with open doors.
* **ORRA-2298_TinSteps_EighteenTins**: Stepped spice rack for a worktop, 0.59 x 0.35 m, 0.29 m high: eighteen lidded tins of one size, copper in front, tin in the middle, brass behind, each with a blank label. ORRA-0298 is the wall rack, ORRA-1798 the turning stand in use.
* **ORRA-2299_ScrubbedTable_BenchesUp**: Long scrubbed table with turned legs after the evening washing-up, 2.20 x 0.84 m, 0.76 m high; two benches lie upside down on it so that the floor can be mopped, 1.22 m high in all. The benches are part of the mesh. ORRA-0299 is the free table, ORRA-1799 the one laid for six.
* **ORRA-2300_PorcelainSink_CastLegs**: White trough sink on two dark green cast legs, 1.10 x 0.51 m, rim at 0.88 m, 20 cm deep, with a tiled back to 1.38 m, two brass taps on a copper pipe, a brass drain with a copper trap, a towel rail and soap. The basin is empty and clean. ORRA-0300 is the stone basin, ORRA-1800 the wooden stand with tubs.
* **ORRA-2781_StrappedRange_BrickFoot**: Old box range, 1.06 x 0.58 m, hob at about 0.80 m: the plate has sagged over the fire and cracked across, two iron straps hold it; one bent leg is gone and stands on bricks, the fire door is pulled open by a wire, the rusty flue carries a tin patch. It still cooks. ORRA-0281 is the sound range, ORRA-1781 and 2281 the ones in better houses.
* **ORRA-2782_BandedOven_RubbleDrum**: Village oven of uncertain age: a low drum of rubble, 1.9 m across, and a clay dome that has cracked and is held by two iron hoops with screw locks, patched with paler clay, black above the mouth. Baking floor at 0.66 m, top at 1.32 m; the stone door leans beside it, logs lie in the ash hole. No fire. The dome is hollow. ORRA-1782 is the lime-washed garden oven, ORRA-1282 the town oven.
* **ORRA-2783_ProppedHearth_OddTiles**: Wide hearth of an old house, 1.66 m between the outer edges, opening 1.04 m: half the jamb tiles have gone or been replaced by odd ones, the oak lintel is charred and cracked, tied with two straps and carried by an iron post, embers glow under a trivet. Shelf at 1.37 m. The post stands inside the opening on purpose. ORRA-1283 is the hall hearth, ORRA-2283 the polished one.
* **ORRA-2784_HollowedCounter_CrateDrawer**: Old bakery counter, 1.58 x 0.66 m, about 0.86 m high: the top is hollow by 17 mm where people have kneaded, a burnt place is covered with nailed tin, one leg has a new foot scarfed on and bolted, one drawer front comes from a crate and is pulled by a rope. ORRA-0284 is the first counter, ORRA-2284 the scrubbed one.
* **ORRA-2785_TiedSlab_IronBand**: Heavy stone worktop that broke across and was put back together: two leaded cramps on top, an iron band round the edge, a dry stone pier on the left, a trestle on the right and a branch wedged under the crack. 1.46 x 0.60 m, 0.88 m high, with a shallow dip where dough is worked. ORRA-0285 is the first worktop, ORRA-2285 the honed one.
* **ORRA-2786_KeyedBoard_BurntRings**: Kneading board that split twice along the grain and was drawn together with four butterfly keys: 66 x 46 cm, hollow in the middle, with the burnt rings of three pots, a singed corner and one new batten below. An old scraper lies on it. ORRA-0286 is the first board, ORRA-2286 the one drying in its stand.
* **ORRA-2787_BoundPin_WhittledPeg**: Rolling pin after a lifetime: 36 cm, worn thin in the middle, split at one end and bound twice with waxed cord, one grip replaced by a whittled peg. It lies on an old folded cloth, 55 cm long over the grips. ORRA-0287 is the plain pin, ORRA-2287 the washed set.
* **ORRA-2788_AshBreads_BurntPeel**: Five flat breads baked straight in the ashes, 21 to 23 cm wide with burnt blisters, stacked on the blade of an old baker's peel whose edge is charred and whose handle has broken off. 84 cm long in all. ORRA-0288 is the stack of loaves, ORRA-2288 the cooling rack.
* **ORRA-2789_NailBeam_PatchedPans**: Smoke-black beam, 1.70 m long, on two iron hangers, with forged nails driven in wherever one was needed: two iron pans with riveted patches, a black copper one, an old sieve, a ladle, a string of garlic and a rusty lid on a cord. ORRA-0289 is the plain wall rack, ORRA-2289 the polished copper.
* **ORRA-2790_RivetedPot_BoardLid**: Round-bellied iron pot, about nine litres, 30 cm wide: a steel patch riveted over a hole, one leg replaced with a flat bar, a bail of twisted wire and a wooden board with a burnt edge for a lid. The black inside is a separate floor. 40 cm high with the bail up. ORRA-0290 is the sound pot, ORRA-2290 the enamelled one.
* **ORRA-2791_TinSpoutKettle_Dented**: Kettle that has stood in the fire for decades: soot over copper, dents all round, the lost spout replaced by a soldered tin one with a stay, a whittled lid knob on a chain and cord round the bail. 27 cm high with the bail up, about 2.5 litres. ORRA-0291 is the round kettle, ORRA-2291 the polished one.
* **ORRA-2792_HoopedMortar_ScrewLock**: Old dark stone mortar, 22 cm wide and 15 cm high, cracked down two sides with a chipped rim, drawn together by an iron hoop with a screw; the stump of the pestle sits in a new wooden grip. Some crushed grain inside. ORRA-0292 is the round mortar, ORRA-2292 the white one on a foot.
* **ORRA-2793_StapledBowl_Onions**: Cream earthenware bowl that split from rim to foot and was mended with five iron staples, three chips in the rim; it is no longer tight, so it holds onions and garlic. 30 cm wide, 10 cm high. ORRA-0293 is the ribbed bowl, ORRA-2293 the washed set.
* **ORRA-2794_StapledPlate_OnWireStand**: Cream dinner plate, 26 cm, crazed all over and once broken in two: four iron staples on the back hold it, a bit of the rim is missing. It stands on a bent-wire stand, kept rather than used. The close-up shows the back. ORRA-0294 is the plain plate, ORRA-2294 the row in a rack.
* **ORRA-2795_WornSpoon_SplicedHandle**: Wooden stirring spoon, 33 cm, that has scraped the same pot for a generation: one side of the tip is rubbed away at a slant, the edge is singed, the broken handle is spliced with a new stick and two bindings of cord. It rests on a piece of roof slate. ORRA-0295 is the serving spoon, ORRA-2295 the polished set.
* **ORRA-2796_HollowedBoard_WireLoops**: Chopping board, 40 x 27 cm, hollowed 13 mm deep by the knife, split along the grain and held by two loops of wire, with the burnt ring of a hot pan; on it a knife ground down to a thin blade. ORRA-0296 is the bread board with ring handle, ORRA-2296 the rack of clean ones.
* **ORRA-2797_PatchedLarder_ClothDoor**: Old larder, 1.02 x 0.44 m, 1.74 m high: the left door has lost most of its paint and is patched with tin and copper, hung on leather and pulled by a rope; a striped cloth on a rod stands in for the right one; the front right foot has rotted off and stands on a stone. Crock, bottle and basket on top. ORRA-0297 is the pantry, ORRA-2297 the glazed larder.
* **ORRA-2798_CrateRack_OddJars**: Spice rack nailed together from crate boards, 0.62 x 0.13 m and 0.64 m high with its two hanging ears: seventeen jars, crocks, bottles and tins, no two alike, two of them closed with cloth and string. ORRA-0298 is the first rack, ORRA-2298 the one with matching tins.
* **ORRA-2799_RingedTable_OddSeats**: Family table of an old house, 1.92 x 0.82 m, 0.75 m high: burnt rings of pots, places worn hollow by elbows, one new leg, the stretcher tied with rope, and three seats that do not match (round stool, small cask, box stool). A pot of stew, bowls and half a loaf stand on it; everything is one mesh. ORRA-0299 is the free table, ORRA-2299 the scrubbed one.
* **ORRA-2800_ProppedSink_LeadPatch**: Stone sink of an old scullery, 1.06 x 0.58 m, rim at 0.84 m and worn 3 cm lower in front: the crack is covered with a nailed lead patch, another lies round the drain, the right end is carried by a mended post and an iron bracket, a clay pipe drips into a bucket. The brass tap is bound with rag. ORRA-0300 is the wall basin, ORRA-2300 the white trough.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AmberGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrumb | 0.25 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_BreadDough | 0.25 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CheeseAtlas | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_Smoked | 0.5 | 512 px | 0.3 x 0.3 x 0.33, everywhere |
| M_BM_FishSkins | 1.0 | 1024 px |  |
| M_BM_FlourHeap | 0.4 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_SlateBlue | 0.5 | 1024 px | 0.3 x 0.43 x 0.56, everywhere |
| M_BM_GlazedCream_White | 0.5 | 1024 px | 1.22 x 1.26 x 1.32, everywhere |
| M_BM_GrainHeap | 0.2 | 1024 px |  |
| M_BM_IronPaintRusted | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_KitchenTimber_Scrubbed | 1.0 | 1024 px | 1.42 x 1.46 x 1.44, everywhere |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Limewash | 2.0 | 2048 px | 1.62 x 1.6 x 1.52, everywhere |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_OvenBrick_Sooted | 0.5 | 1024 px | 0.34 x 0.3 x 0.29, everywhere |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Charred | 2.0 | 2048 px | 0.17 x 0.15 x 0.145, everywhere |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 30 passed clean, 30 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1781_DinnerRange_LidUp: pivot: origin is 0.058 m outside the bounds
* ORRA-1781_DinnerRange_LidUp: uv_area: 336 of 26728 triangles (1.26%) have no UV area
* ORRA-1781_DinnerRange_LidUp: texel_density: M_BM_FoodSkins: 3.22x the density its 1.0 m tile implies
* ORRA-1784_BakerTable_ProofingCloth: texel_density: M_BM_FoodSkins: 2.1x the density its 1.0 m tile implies
* ORRA-1785_CornerTop_Preserving: uv_area: 420 of 24632 triangles (1.71%) have no UV area
* ORRA-1785_CornerTop_Preserving: texel_density: M_BM_FishSkins: 3.53x the density its 1.0 m tile implies; M_BM_FoodSkins: 2.16x the density its 1.0 m tile implies
* ORRA-1786_PieBoard_CutPastry: texel_density: M_BM_FoodSkins: 4.75x the density its 1.0 m tile implies
* ORRA-1789_LadderRack_OnRopes: texel_density: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies; M_BM_BarkFissured: 3.84x the density its 1.0 m tile implies; M_BM_FoodSkins: 2.73x the density its 1.0 m tile implies
* ORRA-1790_StewPot_LidAside: uv_area: 112 of 5612 triangles (2.00%) have no UV area
* ORRA-1790_StewPot_LidAside: texel_density: M_BM_FoodSkins: 5.56x the density its 1.0 m tile implies
* ORRA-1792_HerbMortar_Square: texel_density: M_BM_FoodSkins: 3.03x the density its 1.0 m tile implies; M_BM_BarkFissured: 4.63x the density its 1.0 m tile implies
* ORRA-1793_BatterRing_WhiskAndEggs: texel_density: M_BM_RopeFibre: 4.94x the density its 0.125 m tile implies
* ORRA-1794_SupperPlate_FishAndGreens: uv_area: 252 of 5580 triangles (4.52%) have no UV area
* ORRA-1794_SupperPlate_FishAndGreens: texel_density: M_BM_FishSkins: 6.53x the density its 1.0 m tile implies; M_BM_FoodSkins: 3.63x the density its 1.0 m tile implies
* ORRA-1796_CheeseBoard_KnifeAndRind: texel_density: M_BM_FoodSkins: 2.25x the density its 1.0 m tile implies
* ORRA-1797_CornerLarder_OpenDoors: texel_density: M_BM_FoodSkins: 5.25x the density its 1.0 m tile implies
* ORRA-1798_SpiceWheel_Turning: uv_area: 90 of 16046 triangles (0.56%) have no UV area
* ORRA-2283_TiledFender_WaveRoundel: uv_area: 222 of 19196 triangles (1.16%) have no UV area
* ORRA-2285_HonedTop_DrainGrooves: texel_density: M_BM_FoodSkins: 2.87x the density its 1.0 m tile implies
* ORRA-2286_BoardStand_Drying: texel_density: M_BM_RopeFibre: 5.47x the density its 0.125 m tile implies
* ORRA-2289_CopperRail_SevenPans: pivot: origin is 0.052 m outside the bounds
* ORRA-2781_StrappedRange_BrickFoot: pivot: origin is 0.074 m outside the bounds
* ORRA-2784_HollowedCounter_CrateDrawer: texel_density: M_BM_RopeFibre: 3.38x the density its 0.125 m tile implies
* ORRA-2785_TiedSlab_IronBand: texel_density: M_BM_FoodSkins: 2.5x the density its 1.0 m tile implies
* ORRA-2787_BoundPin_WhittledPeg: texel_density: M_BM_RopeFibre: 6.57x the density its 0.125 m tile implies
* ORRA-2788_AshBreads_BurntPeel: uv_area: 90 of 5509 triangles (1.63%) have no UV area
* ORRA-2788_AshBreads_BurntPeel: texel_density: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies
* ORRA-2789_NailBeam_PatchedPans: pivot: origin is 0.146 m outside the bounds
* ORRA-2789_NailBeam_PatchedPans: texel_density: M_BM_RopeFibre: 5.19x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.82x the density its 1.0 m tile implies
* ORRA-2791_TinSpoutKettle_Dented: texel_density: M_BM_RopeFibre: 4.34x the density its 0.125 m tile implies
* ORRA-2792_HoopedMortar_ScrewLock: texel_density: M_BM_RopeFibre: 5.82x the density its 0.125 m tile implies
* ORRA-2793_StapledBowl_Onions: texel_density: M_BM_FoodSkins: 2.39x the density its 1.0 m tile implies
* ORRA-2795_WornSpoon_SplicedHandle: texel_density: M_BM_RopeFibre: 7.01x the density its 0.125 m tile implies
* ORRA-2796_HollowedBoard_WireLoops: uv_area: 140 of 7946 triangles (1.76%) have no UV area
* ORRA-2796_HollowedBoard_WireLoops: texel_density: M_BM_RopeFibre: 7.72x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.22x the density its 1.0 m tile implies
* ORRA-2797_PatchedLarder_ClothDoor: texel_density: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies
* ORRA-2798_CrateRack_OddJars: texel_density: M_BM_RopeFibre: 5.8x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.46x the density its 1.0 m tile implies
* ORRA-2799_RingedTable_OddSeats: texel_density: M_BM_RopeFibre: 3.46x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (M_BM_AmberGlass`, `M_BM_LampGlass`, `M_BM_PaneGlass) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Glow:** `M_BM_LampGlow` (flames, embers, the glowing fire door) is emissive. Drive it with a parameter, so that fires can go out. Smoke, steam and heat are not part of the delivery.
* **Water** in tubs, bowls and buckets is a flat stand-in; swap it for the project's water or leave it opaque.
* **Herbs and garlic leaves** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed).
* Slots ending in `_Replaced`, `_Fresh`, `_Charred`, `_Sooted`, `_Scrubbed`, `_Limewash` and similar are tints of one texture set each; a material instance with another colour is enough.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; very small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 30 files carry a notice (texture finer or coarser than the nominal tile on a small part (26), uv area (8), pivot outside the body, on purpose (4)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Doors, lids, drawers, taps, the hearth crane and the spice stand do not move and have no pivots of their own.
* **Open flames without protection:** the lit range, oven, hearth and tea warmer have no trigger volume or damage. The hulls only stop the player.
* **Drain grooves, holes of the pierced spoon and finger holes** are dark shapes on the surface, not cut in.
* **Hearths need a chimney or a hood** above the shelf; they end below the ceiling.
* **Heavy pieces:** no mesh has more than 100,000 triangles.
* Food was modelled from general knowledge, with ordinary fruit, fish and bread. If Bellmouth eats something else, tell us and the plates change.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1782_GardenOven_FireLit`, `1783_CraneHearth_PotOverFire`, `2282_CubeOven_PantileRoof`, `2782_BandedOven_RubbleDrum` and `2783_ProppedHearth_OddTiles`: the sawn ends of the logs show end grain and rings; before, they carried the bark texture. `2782` has one more material slot at the end of the list for these ends. In `1783` and `2783` the back plate of the fireplace now reaches into the jambs and the hearth stone, so no light comes through at the sides. Origin, size, connection points and collision are unchanged.
