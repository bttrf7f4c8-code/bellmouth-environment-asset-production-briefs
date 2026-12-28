# Batch_062 - Markets and food: full in the morning, half sold in the evening, covered in bad weather

Catalog rows **ORRA-1861 to 1880** (variant V4, full fresh stock), **ORRA-2361 to 2380** (V5, partly used at the end of the shift) and **ORRA-2861 to 2880** (V6, covered or weather-exposed):
60 assets, 60 meshes. They continue `ORRA-0361` to `0380` (Batch_013) and the household and communal versions (Batch_038).

None is a recoloured copy of an earlier piece. The three groups tell the same market at three moments:
* **V4, the morning:** everything is laid out, sorted and full. Nothing has been bought yet.
* **V5, the evening:** crates are propped up for the last apples, sacks are rolled down, the money is counted, the stall is half shut.
* **V6, bad weather:** small roofs, nets, hoods, waxed cloth, a gutter with a rain tub. Every cover shows how it is held.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the floor, z = 0, in the middle of the piece. The buyer stands at -Y in Blender (Unreal: +Y).
* **Pieces for a table or counter** (`1863`, `1864`, `1875`, `1876`, `2363`, `2364`, `2372`, `2374`, `2375`, `2376`, `2377`, `2863`, `2864`, `2872`): centre of the underside.
* **Hanging:** the herb ladder `1870` has its pivot at the hook, everything is below it. Hook at 2.5 m behind a counter, at 3.7 m over a walkway.
* **Canopies for the vendor's handcart** (`1880`, `2380`, `2880`): centre of the cart bed at the height of the side rails' upper edge. They fit `ORRA-0401` (Batch_015) like the first canopy `ORRA-0380`; put both at the same place and add the height of the rails.

## What each row is
| Row | Morning, full (V4) | Evening, half sold (V5) | Bad weather, covered (V6) |
|---|---|---|---|
| 61 Produce crate | sloping tray, five rows laid one by one | crate propped up, four empties | hinged board lid, money tin |
| 62 Fish baskets | step with four baskets on ice | tub of melted ice, three fish | tanned sail and a net with stones |
| 63 Weighing scale | pans above the beam, weight block | packed in a lined case | glazed house, copper roof |
| 64 Basket of fruit | crown of six kinds | on its side, last pieces | hood of waxed cloth |
| 65 Basket of roots | bunches with fresh leaves | trug with earth and five potatoes | straw nest, wet sack |
| 66 Pottery display | tree with jugs and mugs | going back into the straw | upside down on pegs, bowls full of rain |
| 67 Cloth pile | ten rolls upright | a length is measured off | nine rolls in a ridge tent |
| 68 Sack stack | five open sacks on a slope | three sacks rolled low | deck on capped stones, board roof |
| 69 Oil jars | six sealed jars on steps | the last oil runs through a funnel | wrapped, tied, one in use |
| 70 Herb bundles | rope ladder, seventeen bundles | horse with empty strings | round shake roof |
| 71 Cured fish | wheel on a barrel | block, three bundles left | small gable roof, nets |
| 72 Fruit strings | curtain in an arch | cut lengths, loose fruit | case with gauze walls |
| 73 Flour barrel | twelve bags on a ring shelf | laid forward on a cradle | cone lid, waxed skirt |
| 74 Bread | three crates on steps | crumbs and the rest | hutch with a canvas blind |
| 75 Cheese | two floors, nothing cut | cut wheels, damp cloth | wire safe, lead roof |
| 76 Till | sloping board with coin grooves | counting board, empty box | on a post, own copper roof |
| 77 Price signs | six sawn signs on arms | clean slates in a rack | board with run chalk |
| 78 Rain-covered tray | full, cloth falls to the front | cover wound back | gutter, pipe and tub |
| 79 Closed stall | cloth bulges over full tables | half shut, one side laced | lashed for a storm |
| 80 Cart canopy | hung full of goods | pushed together | curtains, laced corner |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1861_CrossLegTray_FiveRows | primary | 1.36 x 0.81 x 1 | one-off | 42,674 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1862_FishStep_FourRoundBaskets | primary | 1.32 x 1.11 x 0.9 | one-off | 59,134 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1863_CounterScale_WeightBlock | primary | 0.61 x 0.35 x 0.31 | one-off | 15,216 | 4 | centre of the base, resting on a table |
| ORRA-1864_FruitCrown_RoundBasket | primary | 0.63 x 0.63 x 0.34 | one-off | 33,782 | 2 | centre of the base, resting on a table |
| ORRA-1865_BunchBasket_OnCrate | primary | 0.81 x 0.59 x 0.6 | one-off | 39,524 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1866_PotterTree_RoundTable | primary | 1.24 x 1.24 x 1.89 | one-off | 42,218 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1867_ClothTrough_TenRolls | primary | 1.45 x 0.56 x 1.31 | one-off | 63,576 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1868_SlantFrame_FiveSacks | primary | 1.64 x 0.95 x 0.87 | one-off | 21,546 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1869_StepBench_SealedJars | primary | 1.44 x 0.75 x 1.09 | one-off | 34,470 | 8 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1870_RopeLadder_FreshHerbs | primary | 1.02 x 0.27 x 1.56 | one-off | 40,613 | 1 | at the hook or beam it hangs from; everything is below it |
| ORRA-1871_FishWheel_BarrelTop | primary | 1.25 x 1.24 x 1.14 | one-off | 41,226 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1872_ArchFrame_FruitCurtain | primary | 1.1 x 0.48 x 1.84 | one-off | 64,348 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1873_FlourBarrel_RingShelf | primary | 1 x 1.2 x 1.1 | one-off | 23,656 | 3 | centre of the barrel at ground level; the lid leans at -Y (Unreal: +Y) |
| ORRA-1874_BreadSteps_ThreeCrates | primary | 0.86 x 1.12 x 1.16 | one-off | 38,328 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1875_TwoFloorStand_WholeCheeses | primary | 0.7 x 0.7 x 0.55 | one-off | 24,353 | 3 | centre of the base, resting on a table |
| ORRA-1876_SlopingTill_CoinGrooves | primary | 0.42 x 0.44 x 0.48 | one-off | 22,596 | 2 | centre of the underside; the merchant sits at -Y (Unreal: +Y) |
| ORRA-1877_SignPost_SixSawnSigns | primary | 1.2 x 0.48 x 2.41 | one-off | 15,588 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1878_FullTray_RainCloth | primary | 2.21 x 1.47 x 1.72 | one-off | 47,236 | 6 | centre of the table at ground level; the open side is -Y (Unreal: +Y) |
| ORRA-1879_ClosedStall_BulgingCloth | primary | 2.28 x 1.16 x 0.96 | one-off | 48,614 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1880_CartCanopy_HungGoods | primary | 1.8 x 1.26 x 1.74 | one-off | 48,822 | 6 | centre of the cart bed at the height of the side rails' upper edge; the posts reach 0.16 m below it |
| ORRA-2361_TippedCrate_FourEmpties | primary | 0.87 x 0.59 x 0.96 | one-off | 14,758 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2362_MeltedIceTub_ThreeFish | primary | 1.32 x 0.85 x 0.41 | one-off | 49,808 | 2 | centre of the tub at ground level; the baskets stand at +X |
| ORRA-2363_BalanceCase_PackedAway | primary | 0.74 x 0.3 x 0.36 | one-off | 12,814 | 2 | centre of the underside of the case; the merchant sits at -Y (Unreal: +Y) |
| ORRA-2364_BasketOnSide_LastFruit | primary | 0.46 x 0.57 x 0.43 | one-off | 18,366 | 2 | centre of the base, resting on a table |
| ORRA-2365_WillowTrug_LastRoots | primary | 1.11 x 0.63 x 0.4 | one-off | 12,874 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2366_PotCrate_StrawPacking | primary | 1.32 x 1.19 x 0.53 | one-off | 23,196 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2367_MeasuringTable_ClothRunout | primary | 1.6 x 1.04 x 0.96 | one-off | 40,066 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2368_ThreeSacks_RolledLow | primary | 1.8 x 0.92 x 0.49 | one-off | 29,492 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2369_JarCradle_LastOil | primary | 1.12 x 1.02 x 0.8 | one-off | 14,304 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2370_HerbHorse_EmptyStrings | primary | 1.09 x 1.19 x 1.47 | one-off | 26,379 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2371_ChoppingBlock_LastBundles | primary | 1.28 x 0.9 x 1.44 | one-off | 13,102 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2372_StringStand_CutLengths | primary | 0.67 x 0.63 x 0.67 | one-off | 13,938 | 3 | centre of the base, resting on a table |
| ORRA-2373_TiltedBarrel_LastFlour | primary | 1.37 x 1 x 0.85 | one-off | 15,348 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2374_BreadTray_CrumbsAndRest | primary | 0.79 x 0.83 x 0.18 | one-off | 33,046 | 3 | centre of the base, resting on a table |
| ORRA-2375_CheeseBoard_CutWheels | primary | 0.73 x 0.69 x 0.11 | one-off | 18,684 | 3 | centre of the base, resting on a table |
| ORRA-2376_CountingBoard_EmptiedTill | primary | 0.68 x 0.65 x 0.28 | one-off | 21,702 | 4 | centre of the base, resting on a table |
| ORRA-2377_SlateRack_WipedSlates | primary | 0.87 x 0.65 x 0.33 | one-off | 15,688 | 3 | centre of the base, resting on a table |
| ORRA-2378_WoundCover_LastCabbages | primary | 1.58 x 1.32 x 0.86 | one-off | 20,056 | 5 | centre of the tray at ground level |
| ORRA-2379_HalfShutStall_LacedSide | primary | 2.44 x 1.44 x 2.26 | one-off | 59,262 | 9 | centre of the stall at ground level; the open side is -Y (Unreal: +Y) |
| ORRA-2380_SlidingCanopy_PushedBack | primary | 1.74 x 1.04 x 1.62 | one-off | 50,960 | 6 | centre of the cart bed at the height of the side rails' upper edge; the posts reach 0.16 m below it |
| ORRA-2861_PropLidCrate_MoneyTin | primary | 0.98 x 0.86 x 0.83 | one-off | 19,794 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2862_NettedBaskets_FourStones | primary | 0.91 x 0.94 x 0.88 | one-off | 83,480 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2863_GlazedScaleHouse_CopperRoof | primary | 0.78 x 0.71 x 0.79 | one-off | 40,596 | 2 | centre of the base, resting on a table |
| ORRA-2864_HoodedBasket_WaxedCloth | primary | 0.75 x 0.9 x 0.47 | one-off | 41,834 | 2 | centre of the base, resting on a table |
| ORRA-2865_StrawNestHamper_WetSack | primary | 0.98 x 0.89 x 0.53 | one-off | 51,076 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2866_DrainRack_RainBowls | primary | 1.36 x 1.48 x 1.12 | one-off | 19,436 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2867_RidgeTent_ClothRolls | primary | 2.19 x 1.01 x 1 | one-off | 25,870 | 3 | centre of the platform at ground level; the open side is -Y (Unreal: +Y) |
| ORRA-2868_StaddleDeck_BoardRoof | primary | 1.76 x 1.57 x 1.85 | one-off | 22,768 | 7 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2869_WrappedJars_LeadTray | primary | 1.32 x 0.58 x 0.78 | one-off | 52,690 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2870_RoundShakeRoof_HerbRing | primary | 1.26 x 1.26 x 2.23 | one-off | 44,594 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2871_GableRack_BirdNets | primary | 1.54 x 1.27 x 1.94 | one-off | 48,148 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2872_GauzeCase_SixStrings | primary | 0.93 x 1.11 x 0.91 | one-off | 42,014 | 2 | centre of the base, resting on a table |
| ORRA-2873_ConeLidBarrel_WaxedSkirt | primary | 1.03 x 0.79 x 1.3 | one-off | 22,864 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2874_BreadHutch_CanvasBlind | primary | 1.28 x 0.92 x 1.6 | one-off | 29,070 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2875_CheeseSafe_LeadRoof | primary | 0.96 x 0.95 x 1.24 | one-off | 39,532 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2876_PostTill_CopperRoof | primary | 0.66 x 0.6 x 1.71 | one-off | 31,362 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2877_RoofedPriceBoard_RunChalk | primary | 1.58 x 1.1 x 2.19 | one-off | 39,484 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2878_GutterTray_RainTub | primary | 2.05 x 1.53 x 2.15 | one-off | 48,644 | 7 | centre of the tray at ground level; the open side is -Y (Unreal: +Y) |
| ORRA-2879_StormStall_LashedNet | primary | 2.6 x 2.13 x 1.33 | one-off | 54,222 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2880_CurtainCanopy_LacedCorner | primary | 1.82 x 1.15 x 1.85 | one-off | 56,970 | 7 | centre of the cart bed at the height of the side rails' upper edge; the posts reach 0.16 m below it |

### Notes per asset

* **ORRA-1861_CrossLegTray_FiveRows**: Sloping display tray on crossed legs, filled for the morning: tomatoes, pears, green apples, onions and plums laid out one by one in rows on straw, a chalk slate for each. A crate of ribbed squashes stands below. 1.36 x 0.80 m, front edge at 0.66 m, back edge at 0.98 m. Slates carry pictures and strokes, no letters.
* **ORRA-1862_FishStep_FourRoundBaskets**: Fishmonger's step early in the morning: four round baskets tilted towards the buyers, filled with crushed ice, twenty-eight fish in three kinds and weed. The planks are wet, water has dripped on the ground. 1.32 x 1.11 m, steps at 0.34 and 0.64 m, 0.93 m high. The puddles use the project's still-water material. No real species is shown.
* **ORRA-1863_CounterScale_WeightBlock**: Counter scale with the pans above the beam, so nothing hangs in the way: green cast foot with a brass line, pointer in a brass arch, a deep pan of potatoes against three brass weights. Five more weights stand in their block by size. 0.62 x 0.33 m with the block and the folded cloth, 0.35 m high. The pans do not move.
* **ORRA-1864_FruitCrown_RoundBasket**: Shallow round basket for the middle of a stall: apples, quinces, green apples, pears and figs built up in rings to a point, plums in the gaps, three bunches of dark berries over the rim, a checked cloth below. Willow, 0.61 m across, 0.33 m high. The fruit is one mesh with the basket.
* **ORRA-1865_BunchBasket_OnCrate**: Low basket with two handles on an upturned crate: five bunches of carrots and three of beet with fresh leaves, tips to the front, ten small turnips beside them and a row of onions behind. 0.81 x 0.59 m, rim at 0.43 m, leaves up to 0.65 m. Slate with a carrot and five strokes.
* **ORRA-1866_PotterTree_RoundTable**: Potter's tree: a turned post through a round table, eight jugs and thirteen mugs hang on its pegs by their handles, bowls, plates and crocks stand in a ring below, three big pots on the ground between the legs. Four glazes. Table 1.24 m across at 0.58 m, 1.89 m high. Made to be seen from all sides.
* **ORRA-1867_ClothTrough_TenRolls**: Cloth dealer's trough: ten rolls stand upright behind a rail, ordered by colour, and lean a little backwards; on the bench in front three piles of folded lengths and a yard stick with brass marks. 1.48 x 0.58 m, bench at 0.40 m, rolls up to 1.30 m. Six cloth materials of the home sets.
* **ORRA-1868_SlantFrame_FiveSacks**: Dry goods in two sloping rows so that every buyer looks into the sacks: green peas, red lentils and white beans in front, wheat and dark beans behind, filled to a cone, a scoop in each and a slate with a picture on every sack. Corn measure and two filled paper bags at the ends. 1.64 x 0.92 m, 0.84 m high.
* **ORRA-1869_StepBench_SealedJars**: Oil seller's bench at the start of the day: three tall jars in straw sleeves behind, three small ones in front, every mouth closed with wax or tied cloth, an upturned copper funnel and three copper measures ready. 1.44 x 0.74 m, steps at 0.20 and 0.46 m, 1.10 m high.
* **ORRA-1870_RopeLadder_FreshHerbs**: Rope ladder with three rungs, full of freshly cut herbs: seventeen bundles in three kinds, green, purple and broad-leaved, each on its own loop so that it can be taken off. 1.02 m wide, 1.54 m long, hangs from one hook; behind a counter 2.5 m is enough, over a walkway hang it at 3.7 m. No price is written, the slate shows a sprig and three strokes.
* **ORRA-1871_FishWheel_BarrelTop**: A barrel with a round board becomes the smoker's counter: fifty-four split fish laid like the spokes of a wheel in three rings, a standing bundle in the middle, eight small bundles on hooks round the edge. Board 1.12 m across at 0.69 m, 1.15 m high. No real species is shown. Smoked fish needs no ice, so the piece can stand anywhere under a roof.
* **ORRA-1872_ArchFrame_FruitCurtain**: Wooden arch with eleven strings of dried fruit that hang like a curtain: apple rings, plums, apricots and figs, 0.74 to 0.84 m long, each on a loop over the rail. Three bowls of loose fruit on the shelf below. 1.10 x 0.48 m, 1.82 m high. The leaf in the arch is the brass mark used on the other sets, not a sign of a group.
* **ORRA-1873_FlourBarrel_RingShelf**: Flour barrel filled to a cone, with a ring shelf on iron brackets round its belly: twelve filled paper bags ready to hand out, all closed with a rolled top. Wooden scoop in the flour, the lid leans against the shelf. Shelf 1.04 m across at 0.50 m, 1.05 m high. The barrel stands on two skids and stays dry.
* **ORRA-1874_BreadSteps_ThreeCrates**: The first baking of the day in three low crates on a stepped stand: twenty-four small loaves on end like books in front, seven round loaves on edge in the middle, eleven long ones standing behind, every crate lined with another cloth. 0.86 x 1.11 m, long loaves up to 1.12 m. Forty-two loaves, each with its own shape.
* **ORRA-1875_TwoFloorStand_WholeCheeses**: Turned stand with two floors for the middle of a cheese counter: eight whole small cheeses in a ring on paper, above them a tower of three wheels on a rush mat, a green sprig on top. Nothing has been cut yet. 0.70 m across, 0.55 m high. Four little slates show a cheese and strokes.
* **ORRA-1876_SlopingTill_CoinGrooves**: Till box made ready for the day: a sloping board with eight grooves holds 152 coins on edge, sorted by metal and size, behind it nine rolls of coins in coloured paper and two purses. Lid open, lined with green cloth. 0.42 x 0.32 m, 0.15 m high, 0.47 m with the open lid. The coins show a plain ring, no portrait and no writing.
* **ORRA-1877_SignPost_SixSawnSigns**: Price post for the market: six signs sawn out in the shape of the goods, fish, loaf, jug, apple, cheese wheel and carrot, painted in five colours on both sides, below each a slate with strokes for the price. They hang on cords from three pairs of arms. Stone foot 0.48 m across, 1.20 m wide, 2.41 m high; the lowest signs hang at 0.7 m. Pictures only, no letters.
* **ORRA-1878_FullTray_RainCloth**: Greengrocer's tray under a rain cloth on a showery morning: cabbages, salad heads and a heap of tomatoes in three compartments, two more crates below. The cloth falls from the back to the front so that the rain drips clear of the goods; two poles, cords and pegs hold it. Tray 1.60 x 0.84 m at 0.70 m, the cloth ends 1.27 m above the ground in front, so buyers stand outside. 1.62 m high; pegs reach 1.04 m in front of the middle.
* **ORRA-1879_ClosedStall_BulgingCloth**: Closed stall that is still full: the yellow striped cloth bulges over heaps of goods, and below its hem stand crates of potatoes, squashes and onions. Two ropes across and one along hold it, with cast weights at the ends. The shapes under the cloth are closed; there is nothing on the table inside, so do not open it. 2.28 x 1.16 m with the ropes, 0.96 m high.
* **ORRA-1880_CartCanopy_HungGoods**: Sloping yellow striped roof for the vendor's handcart ORRA-0401, high in front and low at the back, hung full of goods: three plaits of bulbs, three strings of peppers, two bundles of herbs, and a shelf with nine jars at the back. It clamps to the outside of the side rails like ORRA-0380 and needs a bed of 1.60 x 0.86 m with rails up to 5 cm thick. 1.80 x 1.25 m, roof 1.60 m above the rails in front.
* **ORRA-2361_TippedCrate_FourEmpties**: Late in the day: the last fourteen apples have been shaken to the front of a crate that is propped up on a block, three empties below it and a fourth stands on end beside them. One apple has rolled to the ground. 0.87 x 0.59 m, 0.96 m high. The crates are nailed boxes of 0.60 x 0.40 m and stack with the ones of the other batches of this family.
* **ORRA-2362_MeltedIceTub_ThreeFish**: What is left at the fishmonger's in the evening: three fish and a few lumps of ice in a tub of cold water, a wooden scoop, a cloth over the rim. Four empty baskets are stacked upside down and drip. 1.32 x 0.84 m with the puddles, tub 0.68 m across, 0.40 m high with the scoop. Water and puddles use the project's still-water material.
* **ORRA-2363_BalanceCase_PackedAway**: The market is over and the scale goes home: beam, two brass pans, rolled chains, unscrewed stand and four weights lie in a lined case, the fifth weight still stands beside it, its place is empty. The lid is open. Case 0.46 x 0.27 m, 0.085 m high, 0.36 m with the open lid. It is the travelling version of the scales in this family, not the same parts as ORRA-1863.
* **ORRA-2364_BasketOnSide_LastFruit**: Fruit basket laid on its side to show that it is nearly empty: two apples and a quince in its mouth, a pear and an apple in front, a board with pieces to taste and a knife. The checked cloth has slipped. 0.46 x 0.57 m, 0.42 m high.
* **ORRA-2365_WillowTrug_LastRoots**: Boat-shaped trug of willow boards at closing time: earth on its bottom, five potatoes, two carrots and a beet are all that is left. Cut leaves, a knife, a scrubbing brush and a damp cloth beside it. Trug 0.66 x 0.38 m, 0.40 m high with the handle, 1.11 x 0.63 m with everything.
* **ORRA-2366_PotCrate_StrawPacking**: The potter packs up: a crate on two battens, straw two thirds up, five pots already bedded in it, four bowls, a jug, a crock and one pot half wrapped in a cloth still wait on the ground. The lid leans behind the crate. Rope handles at both ends. Crate 0.92 x 0.54 m, 0.49 m high, 1.32 x 1.20 m with everything, 0.53 m to the edge of the leaning lid.
* **ORRA-2367_MeasuringTable_ClothRunout**: A length is being measured off: the red-clay cloth runs from its roll over the table and hangs down in front, a yard stick lies on it, shears and chalk are ready. Only a few pieces are left on the shelf and on the table, thread ends on the floor. 1.60 x 1.04 m with the thread ends on the floor, table 0.82 m high. The hanging cloth is a rigid mesh.
* **ORRA-2368_ThreeSacks_RolledLow**: Three sacks at the end of the day, their rims rolled down as they were emptied: wheat, lentils and beans, each lower than the last. The corn measure has been laid down, spilled grain waits for brush and pan, four empty sacks are folded beside the platform. 1.80 x 0.92 m, 0.48 m high.
* **ORRA-2369_JarCradle_LastOil**: The oil seller empties the jars before going home: one lies tied in a cradle and lets the last thread of oil run through a funnel into a bottle, one drains upside down in its frame over a copper dish, the third is corked again. Two filled bottles, a cloth. 1.12 x 1.02 m, 0.80 m high. The thread of oil is a separate part of the mesh with its own amber material; hide it when nobody is at work.
* **ORRA-2370_HerbHorse_EmptyStrings**: Folding wooden horse for herbs at closing time: five bundles are left, empty strings hang where the others were. A sheet below has caught leaves and stalks, the trimmings lie in an oval basket, shears beside it. 1.09 m wide, 0.73 m deep between the feet, 1.46 m high.
* **ORRA-2371_ChoppingBlock_LastBundles**: The smoker's stall in the evening: three bundles are left on a rail with eight hooks. A fish has been cut on the round chopping block, one portion is wrapped and tied, paper and string lie ready, a small tub takes the tails. 1.28 x 0.90 m, 1.44 m high, block 0.58 m high.
* **ORRA-2372_StringStand_CutLengths**: Turned stand on the counter with five fruit strings at the end of the day: customers bought by the length, three have been cut short and end in a bare cord. Loose plums, apricots and figs in a divided tray, shears, a stack of paper cones. 0.63 x 0.43 m, 0.66 m high.
* **ORRA-2373_TiltedBarrel_LastFlour**: The flour barrel is nearly empty and has been laid forward on a cradle so that the scoop still reaches the rest. The lid lies on the ground, a sieve and three filled bags stand by, flour dust on the paving. 1.37 x 1.00 m, 0.85 m high.
* **ORRA-2374_BreadTray_CrumbsAndRest**: Bread tray in the late afternoon: a round loaf, a long one and a cut loaf with four slices are left among the crumbs on a yellow striped cloth, with a bread knife. Two empty baskets and two bags put by for someone behind it. 0.80 x 0.81 m, 0.17 m high.
* **ORRA-2375_CheeseBoard_CutWheels**: Cheese board at the end of the market: a red waxed wheel with less than half left, a washed one down to a wedge, two pieces cut off, rinds on paper, a cutting wire and a knife. Behind the board a last piece, and a whole wheel under a damp cloth. 0.73 x 0.69 m, 0.11 m high.
* **ORRA-2376_CountingBoard_EmptiedTill**: Counting the day's money: the box stands empty except for one purse, its tray lies beside it. On a counting board with a spout 113 coins are stacked in tens, 17 more wait to be sorted. An open account book holds strokes only, no figures. Candle and pencil. The coins show a plain ring, no portrait and no writing. 0.68 x 0.65 m, 0.28 m high.
* **ORRA-2377_SlateRack_WipedSlates**: Price slates at closing time: five are clean and stand in a rack for nine, one lies flat and is half wiped with a damp cloth, one still shows a pear and its strokes. Bowl of water, chalk box. Pictures and strokes only, no letters or figures.
* **ORRA-2378_WoundCover_LastCabbages**: The shower is over and most is sold: the waxed cover has been wound back on its pole and still shields a third of the tray. Four cabbages, six beets, loose leaves and earth are left, a crate with one more head below, a tub has caught the drips.
* **ORRA-2379_HalfShutStall_LacedSide**: Market stall while it is being closed: back and right side curtains are down, the right one is laced to the front post, the front curtain hangs half way in two cords and the left side is still open. Table cleared: folded cloths, two crates, a rope. The cloths are rigid meshes and have no collision of their own.
* **ORRA-2380_SlidingCanopy_PushedBack**: Canopy of a vendor's handcart pushed together at the end of the day: nine cross bars slide with brass rings on two iron rods, the yellow striped cloth hangs between them in eight folds. Nine hooks, on two of them the last plait and a few peppers; two jars and folded cloths on the shelf. Clamps to the side rails of the handcart ORRA-0401 like ORRA-0380.
* **ORRA-2861_PropLidCrate_MoneyTin**: Wayside crate for a wet day, nobody has to stand beside it: apples and pears lie on straw under a hinged lid of lapped boards, which is propped open and sheds the rain to the back. A tin box with a slot takes the money, two slates show picture and price. It stands on two stones.
* **ORRA-2862_NettedBaskets_FourStones**: Three round fish baskets kept cool and dry in bad weather: a tanned sailcloth lies over the stack, a net over it is weighed down by a stone at each corner. The lowest basket shows below the hem. The cloth is a rigid mesh.
* **ORRA-2863_GlazedScaleHouse_CopperRoof**: Balance of a stall that trades in all weathers: it stands in a small varnished house with glass on three sides, a hipped copper roof and two glazed doors, the right one ajar, so that neither rain nor wind reaches the pans. Dried plums on one side, two brass weights on the other, four more in front. The beam does not move.
* **ORRA-2864_HoodedBasket_WaxedCloth**: Fruit basket with a hood like a cradle: three willow hoops carry a waxed cloth, so quinces and plums stay dry while the front stays open for the buyers. Rope handles at both sides, a small slate with picture and price leans in front.
* **ORRA-2865_StrawNestHamper_WetSack**: Hamper of roots on a cold wet morning: potatoes, beets and three bunches of carrots lie in a thick nest of straw that hangs over the rim, a wet sack with two stones covers the back half. The duckboard keeps the hamper out of the puddles.
* **ORRA-2866_DrainRack_RainBowls**: The potter does not mind the rain: jugs, crocks and cups hang upside down on the pegs of a sloping rack and drain, two pegs are free. Four bowls stand the right way up on a low plank and have filled with rainwater. Water in the bowls and on the ground uses the project's still-water material.
* **ORRA-2867_RidgeTent_ClothRolls**: Cloth on a rainy market day: nine rolls lie on a raised platform under a small ridge tent of waxed cloth. Crossed poles at both ends carry it, the back slope is pegged down, the front slope is rolled up and tied so that people can choose. Yard stick and slate. The tent is a rigid mesh; its open ends have no cloth.
* **ORRA-2868_StaddleDeck_BoardRoof**: Grain seller's deck for wet weather: four stones with projecting caps keep damp and mice away, a roof of lapped boards drops the rain behind the deck. Three open sacks with wheat, lentils and beans in front, five closed ones behind and beside them. A waxed rain curtain hangs rolled up under the front edge.
* **ORRA-2869_WrappedJars_LeadTray**: Three oil jars that stand outside in any weather: two are wrapped in waxed cloth and sailcloth, drawn up and tied at the neck, the third is in use and wears a leather cap; its brass tap drips into a small copper pan. Stone block with a lead tray, upturned funnel, slate.
* **ORRA-2870_RoundShakeRoof_HerbRing**: Herb seller's round roof: a cone of split shakes on an eight-sided post keeps the rain off eleven bundles that hang on a willow ring with twelve hooks, one hook is free. A tub with fresh herbs stands behind it. Slate with picture and price at the post. The bundles have no collision.
* **ORRA-2871_GableRack_BirdNets**: Smoked and split fish on three rails under a small roof of split shakes with a lead ridge. Nets on both long sides keep gulls away and let the wind through; the narrow ends stay open for the seller. The nets are real cords, not a texture.
* **ORRA-2872_GauzeCase_SixStrings**: Case for dried fruit that hangs in the open air: six strings on a rod behind walls of gauze, so that air comes in but no wasps. A waxed cloth lies over the small board roof, the gauze door stands open to the left. The gauze is made of real threads 1.1 mm thick, 13.5 mm apart, coarser than real gauze to keep the mesh light.
* **ORRA-2873_ConeLidBarrel_WaxedSkirt**: Flour barrel that can stand in the rain: a copper cone lid throws the water off, a waxed skirt is tied round the staves and leaves the front free. It stands on a board and three stones. The lid is propped open, the scoop is in the flour.
* **ORRA-2874_BreadHutch_CanvasBlind**: Bread hutch for wet days: green box on legs with three shelves, round loaves, long loaves, two rings and two plaits lie dry on cloths. The board roof drops the rain behind the hutch, a striped canvas blind rolls down over the front and is tied two thirds up.
* **ORRA-2875_CheeseSafe_LeadRoof**: Cheese safe for the open market: wire mesh on three sides and in both doors keeps flies out and lets the air through, a sloping lead roof with three rolls keeps the rain off. Eleven cheeses on three shelves, two of them cut; the right door is open. A tub with water under it keeps the air cool. The mesh is made of real wires 1.5 mm thick, 16.5 mm apart.
* **ORRA-2876_PostTill_CopperRoof**: Till for a stall that stays open in the rain: the box sits on an oak post under its own small copper roof, a leather flap on its front edge hangs over the drawer when it rains; here it is thrown back. The drawer is half open and shows coins in five compartments, a small bell hangs at the roof. The coins show a plain ring, no portrait and no writing. The drawer does not move.
* **ORRA-2877_RoofedPriceBoard_RunChalk**: Price board of a market in the rain: six slates with chalk pictures and strokes hang under a small shake roof. The upper row stayed dry, on the lower row the chalk has started to run, one price has been washed off. Chalk and a wet cloth lie on the shelf. Pictures and strokes only, no letters or figures.
* **ORRA-2878_GutterTray_RainTub**: Vegetable tray built for rain: a striped cloth with a waxed one tied over it falls to the back, a copper gutter takes the water through a pipe into a tub. Seven squashes, a heap of beets and turnips, onions in a crate below. The water in the tub uses the project's still-water material.
* **ORRA-2879_StormStall_LashedNet**: Market stall lashed down before a storm: the roof poles are taken off, a tarred sheet runs over a ridge pole and the table, a net lies over it and three ropes hold everything, each with a stone at both ends. Empty crates stand under the table. Cloth and net are rigid meshes.
* **ORRA-2880_CurtainCanopy_LacedCorner**: Rain canopy for the vendor's handcart ORRA-0401: hipped roof of waxed cloth, back and right side closed by curtains that are laced round the corner post, the left curtain is gathered and tied, the front one rolled up. A plait of bulbs and a string of peppers hang dry on cords from the ridge. Clamps to the side rails like ORRA-0380.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AmberGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_AwningStriped | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrumb | 0.25 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CheeseAtlas | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_ClothStripedYellow | 1.0 | 1024 px |  |
| M_BM_CrushedIce | 0.5 | 1024 px |  |
| M_BM_FishSkins | 1.0 | 1024 px |  |
| M_BM_FishSkins_Smoked | 1.0 | 1024 px | 1.35 x 1 x 0.52, everywhere |
| M_BM_FlourHeap | 0.4 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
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
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Clay | 1.0 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenOat_Washed | 1.0 | 1024 px | 1.1 x 1.14 x 1.18, everywhere |
| M_BM_LinenSprig | 0.6 | 1024 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_NoticePaper_Buff | 0.6 | 1024 px | 1.16 x 0.98 x 0.7, everywhere |
| M_BM_NoticePaper_Rose | 0.6 | 1024 px | 1.18 x 0.82 x 0.72, everywhere |
| M_BM_NoticePaper_Sage | 0.6 | 1024 px | 0.8 x 0.98 x 0.82, everywhere |
| M_BM_OvenBrick_Sooted | 0.5 | 1024 px | 0.34 x 0.3 x 0.29, everywhere |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedBlue | 0.125 | 512 px | 0.3 x 0.46 x 0.62, everywhere |
| M_BM_RopeFibre_DyedOchre | 0.125 | 512 px | 1.3 x 0.82 x 0.3, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_RopeFibre_Tarred | 0.125 | 512 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_RushCord | 0.25 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_Tarred | 1.0 | 1024 px | 0.17 x 0.16 x 0.155, everywhere |
| M_BM_SailTanned | 1.0 | 1024 px |  |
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
| M_BM_TrackBallast | 1.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolCheck | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 16 passed clean, 44 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1861_CrossLegTray_FiveRows: texel_density: M_BM_FoodSkins: 2.61x the density its 1.0 m tile implies
* ORRA-1862_FishStep_FourRoundBaskets: texel_density: M_BM_FishSkins: 4.14x the density its 1.0 m tile implies; M_BM_RopeFibre: 5.16x the density its 0.125 m tile implies
* ORRA-1863_CounterScale_WeightBlock: texel_density: M_BM_FoodSkins: 2.45x the density its 1.0 m tile implies
* ORRA-1864_FruitCrown_RoundBasket: texel_density: M_BM_FoodSkins: 2.67x the density its 1.0 m tile implies
* ORRA-1865_BunchBasket_OnCrate: texel_density: M_BM_RopeFibre: 4.8x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.67x the density its 1.0 m tile implies
* ORRA-1869_StepBench_SealedJars: texel_density: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies
* ORRA-1870_RopeLadder_FreshHerbs: texel_density: M_BM_RopeFibre: 3.79x the density its 0.125 m tile implies
* ORRA-1871_FishWheel_BarrelTop: texel_density: M_BM_RopeFibre: 3.81x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 4.13x the density its 1.0 m tile implies
* ORRA-1872_ArchFrame_FruitCurtain: texel_density: M_BM_RopeFibre: 5.95x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.68x the density its 1.0 m tile implies
* ORRA-1876_SlopingTill_CoinGrooves: texel_density: M_BM_RopeFibre: 5.15x the density its 0.125 m tile implies
* ORRA-1877_SignPost_SixSawnSigns: texel_density: M_BM_RopeFibre: 4.96x the density its 0.125 m tile implies
* ORRA-1878_FullTray_RainCloth: texel_density: M_BM_FoodSkins: 2.69x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-1879_ClosedStall_BulgingCloth: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies
* ORRA-1880_CartCanopy_HungGoods: texel_density: M_BM_FoodSkins: 4.48x the density its 1.0 m tile implies; M_BM_RopeFibre: 4.21x the density its 0.125 m tile implies
* ORRA-2361_TippedCrate_FourEmpties: texel_density: M_BM_FoodSkins: 2.51x the density its 1.0 m tile implies
* ORRA-2362_MeltedIceTub_ThreeFish: texel_density: M_BM_FishSkins: 3.55x the density its 1.0 m tile implies
* ORRA-2364_BasketOnSide_LastFruit: texel_density: M_BM_FoodSkins: 2.52x the density its 1.0 m tile implies
* ORRA-2365_WillowTrug_LastRoots: texel_density: M_BM_RopeFibre: 4.13x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.29x the density its 1.0 m tile implies
* ORRA-2366_PotCrate_StrawPacking: texel_density: M_BM_RopeFibre: 2.88x the density its 0.125 m tile implies
* ORRA-2369_JarCradle_LastOil: texel_density: M_BM_RopeFibre: 3.01x the density its 0.125 m tile implies
* ORRA-2370_HerbHorse_EmptyStrings: texel_density: M_BM_RopeFibre: 4.8x the density its 0.125 m tile implies
* ORRA-2371_ChoppingBlock_LastBundles: texel_density: M_BM_RopeFibre: 3.62x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 3.41x the density its 1.0 m tile implies; M_BM_FishSkins: 2.08x the density its 1.0 m tile implies
* ORRA-2372_StringStand_CutLengths: texel_density: M_BM_RopeFibre: 5.95x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.59x the density its 1.0 m tile implies
* ORRA-2376_CountingBoard_EmptiedTill: texel_density: M_BM_RopeFibre: 5.15x the density its 0.125 m tile implies
* ORRA-2377_SlateRack_WipedSlates: uv_area: 120 of 15688 triangles (0.76%) have no UV area
* ORRA-2378_WoundCover_LastCabbages: texel_density: M_BM_RopeFibre: 3.96x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.04x the density its 1.0 m tile implies
* ORRA-2379_HalfShutStall_LacedSide: texel_density: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-2380_SlidingCanopy_PushedBack: texel_density: M_BM_RopeFibre: 3.71x the density its 0.125 m tile implies; M_BM_FoodSkins: 4.3x the density its 1.0 m tile implies
* ORRA-2861_PropLidCrate_MoneyTin: texel_density: M_BM_FoodSkins: 2.45x the density its 1.0 m tile implies
* ORRA-2862_NettedBaskets_FourStones: texel_density: M_BM_RopeFibre: 3.75x the density its 0.125 m tile implies
* ORRA-2863_GlazedScaleHouse_CopperRoof: texel_density: M_BM_FoodSkins: 6.14x the density its 1.0 m tile implies
* ORRA-2864_HoodedBasket_WaxedCloth: texel_density: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.75x the density its 1.0 m tile implies
* ORRA-2865_StrawNestHamper_WetSack: texel_density: M_BM_FoodSkins: 2.26x the density its 1.0 m tile implies; M_BM_RopeFibre: 4.68x the density its 0.125 m tile implies
* ORRA-2867_RidgeTent_ClothRolls: texel_density: M_BM_RopeFibre: 3.8x the density its 0.125 m tile implies
* ORRA-2868_StaddleDeck_BoardRoof: texel_density: M_BM_RopeFibre: 3.3x the density its 0.125 m tile implies
* ORRA-2869_WrappedJars_LeadTray: texel_density: M_BM_RopeFibre: 4.75x the density its 0.125 m tile implies
* ORRA-2870_RoundShakeRoof_HerbRing: texel_density: M_BM_RopeFibre: 4.35x the density its 0.125 m tile implies
* ORRA-2871_GableRack_BirdNets: texel_density: M_BM_RopeFibre: 4.1x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 3.41x the density its 1.0 m tile implies
* ORRA-2872_GauzeCase_SixStrings: texel_density: M_BM_RopeFibre: 5.95x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.68x the density its 1.0 m tile implies
* ORRA-2873_ConeLidBarrel_WaxedSkirt: texel_density: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies
* ORRA-2874_BreadHutch_CanvasBlind: texel_density: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies
* ORRA-2878_GutterTray_RainTub: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-2879_StormStall_LashedNet: texel_density: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies
* ORRA-2880_CurtainCanopy_LacedCorner: texel_density: M_BM_FoodSkins: 3.02x the density its 1.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_AmberGlass`, `M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** in bowls, tubs and puddles uses `M_BM_WaterFilm` or the project's own still-water material. The puddles are flat sheets 1 to 2 mm above the ground: on a sloping street sink or remove them, or use a decal.
* **Ice** uses one opaque material with a light, rough surface. A subsurface material looks better if you have one.
* **Nets, gauze and wire mesh** (`2862`, `2871`, `2872`, `2875`, `2879`) are real threads and wires, no cut-out texture. They cost triangles and can shimmer from far away: use a lower detail level, or replace them there by a masked plane.
* **Leaves** use the two-sided foliage atlas; the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* Slots ending in `_White`, `_Dark`, `_Buff`, `_Sage`, `_Rose`, `_Tarred` and similar are tints of one texture set each; a material instance with another colour is enough.

## Putting a market together
* Do not mix the three groups on one square at the same moment. V4 and V6 go together on a wet morning, V5 stands alone at closing time.
* The rows are made as a before and after: exchange `1868` for `2368`, `1874` for `2374` and so on at the same place when the day in the game moves on. The pieces have different footprints, see the table below.
* The stalls themselves come from Batch_013 and Batch_038; the counter pieces of this batch are made for a table height of 0.75 to 0.90 m.
* Goods are part of the mesh of their basket or tray. Single fruits cannot be picked up.
* Slates, signs and coins show pictures and strokes only, no letters or figures of a real script. The coins show a plain ring. The fish are of no real species. If the project has its own money or signs, tell us and they change.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small and hanging pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, paving and tables are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 44 files carry a notice (texture finer or coarser than the nominal tile on a small part (43), uv area (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Lids, doors, scales, bells, blinds and curtains are posed and part of one mesh. Cloth is a thin closed sheet that hangs still.
* **The full pieces are heavy for props of their size,** because every fruit, fish and coin is a body of its own. The five heaviest, in triangles: `2862` 83,480, `1872` 64,348, `1867` 63,576, `2379` 59,262, `1862` 59,134. Without Nanite they need made or automatic detail levels before a whole market is filled with them.
* **Repeats are noticed.** The same bitten slice or rolled sack twice in one view gives the copy away: use each V5 piece once per square.
* **Leaves of cabbages, salads and herbs are flat cards.** They look right from standing height, not from a hand's width.
* **`1879` is empty under its cloth.** The bulges are closed shapes; do not open the stall.
* **The canopies `1880`, `2380` and `2880` have only been set on the numbers of `ORRA-0401`,** not tried on the cart in Unreal.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2868_StaddleDeck_BoardRoof`: the necks of the tied sacks are closed. Origin, size, connection points, collision and material names are unchanged.
