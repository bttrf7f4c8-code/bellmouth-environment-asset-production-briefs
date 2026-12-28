# Batch_038 - Markets and food: household and communal versions

Catalog rows **ORRA-0861 to ORRA-0880** (variant V2, small household vendor) and **ORRA-1361 to ORRA-1380** (variant V3, large communal market): 40 assets and seven companion pieces (parts that move). They are the
small and the large sister of the set `ORRA-0361` to `0380` (Batch_013).

None is a scaled copy. The small pieces belong to people who sell from a doorstep, out of a back basket or from a folding stand: they can be carried, folded or hung on a house wall. The large ones belong to a market
that is there every day: they are open to two sides, stand on skids and green iron frames, and hold stock for many buyers. Striped and cream cloth, dark green iron, copper and pale stone follow the project owner's
concept pictures.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the ground:** z = 0 is the ground, the buyers stand on the -Y side (Unreal: +Y). The pivot is the middle of the footprint. The market pieces have no foundation: on a slope they need a level spot.
* **On a table or a cart bed:** `0863`, `0864`, `0875`, `0876` and `0877` stand on z = 0 as on a table top.
* **On the wall:** the back of `0871` is the plane y = 0; hang it at 1.50 m, the fish reach 0.44 m below the pivot.
* **From above:** `0870` hangs from a hook at the pivot and reaches 0.89 m down. `1370` hangs from the ceiling at z = 0 and reaches 1.22 m down; a room of 3.35 m leaves 2.13 m under the herbs.
* **On a vehicle:** the pivot of the rain hood `0880` lies between the rails of the hand truck `ORRA-0901`, at (-0.0195, 0, 0.98) m of the truck. The pivot of the canopy `1380` is the middle of the bed of the long dray `ORRA-1401`, 0.86 m above
  the ground.

## Moving parts
Each is a separate mesh with the pivot on its axis. The place on the fixed part is in `manifest.json` under `snap.connections`. The angles and ways below were run through with the finished files; nothing cuts into the fixed part. The draw rod of the scale just touches its guide ring at the end of the swing.

| Part | Belongs to | Movement (Blender axes) |
|---|---|---|
| `0863` Beam with pan and weight | Steelyard_Stand, point `beam_pivot` | swings round Y, 8 degrees either way |
| `0872` Star with six loops of dried fruit | StringStar_Stand, point `star_pivot` | turns round Z without end |
| `0875` Bell of glass | CheeseStand_Turned, point `bell_seat` | lifts straight up |
| `0876` Lid | BeltTill_Box, point `lid_slide` | slides 0.23 m to +X |
| `1363` Arm of the scale | PlatformScale_Body, point `arm_pivot` | swings round Y, 1.5 degrees either way |
| `1369` Jar, used three times | OilCradles_Stand, points `jar_1` to `jar_3` | tips round X from 0 to 75 degrees, the neck comes down to the front |
| `1376` Drawer | CashDesk_Grille, point `drawer` | slides 0.30 m to +Y, to the seller |

## Clear heights
Lowest point over the place where buyers stand, measured in the finished files: umbrella `0878` 2.10 m, lamps of the price board `1377` 2.11 m, roof of the stall `1378` 2.40 m at its edge and 2.30 m at the front of the table. Under the wing of the canopy `1380`,
set on the dray, it is 2.15 m; its two stays come down to 2.07 m close to the wheels. The lamps of `1361` hang at 1.98 m, but over the goods, not over the walkway.

## Pieces that go together
* **Table of a small seller:** `0863`, `0875`, `0876` and `0877` were made for one table of 1.6 m or more.
* **Fish side:** `1362` herring baskets, `1371` press stack and `1363` platform scale. A herring basket is 0.51 m wide, the plate of the scale 0.60 m.
* **After hours:** `0879` and `1379` are closed, `0880` covers the truck. Use them for the night state of a market.
* **Cart stall:** `ORRA-1401` with `1380`; small pieces such as `0861` and `0864` stand on its bed.

## Sizes
| Row | Household (V2) | Communal (V3) |
|---|---|---|
| 61 Produce crates | two boxes on a doorstep, 0.62 m | stepped terrace open to two sides, 2.44 m |
| 62 Fish baskets | two pot-bellied creels | seven herring baskets on a skid, 1.60 m |
| 63 Market scales | steelyard with a pan for the table | platform scale, 1.28 m high |
| 64 Fruit basket | trug of split boards, 0.54 m | rack of green iron with tilted baskets, 2.14 m |
| 65 Root basket | back pannier, 0.91 m high | hamper on a push trolley, 1.41 m |
| 66 Pottery | pots on a cloth on the ground, 1.21 m | stand for both sides, 2.32 m |
| 67 Cloth | pedlar's pack frame, 1.06 m high | gantry with hanging cloths and bolts, 2.80 m |
| 68 Grain sacks | bench with small sacks, 1.07 m | stack of fourteen sacks with five open ones, 1.87 m |
| 69 Oil jars | carrier for four jars | three big jars that tip in cradles, 2.26 m |
| 70 Herbs | hoop with nine bundles | grid under the ceiling, 2.11 m |
| 71 Dried fish | peg board for the wall, 0.86 m | press stack with bundles, 2.24 m |
| 72 Dried fruit | star with six loops | garlands on two rails over four trays, 2.46 m |
| 73 Flour | keg on a stool | cask on a frame with slide gate and sack, 1.92 m high |
| 74 Bread | tray on a folding stand, 0.64 m | cart with three steps, 2.28 m |
| 75 Cheese | turned stand with a glass bell | wall of wheels with a cutting table, 2.10 m |
| 76 Money box | belt till, 0.42 m with its strap | pay desk with a brass grille, 1.25 m |
| 77 Price board | block with five placards | twelve slates under a copper roof with lamps, 2.46 m |
| 78 Produce stall | sloping tray under an umbrella | butterfly stall over a long table, 4.11 m |
| 79 Closed stall | covered trestle table, 1.80 m | double stall with laced walls, 5.32 m |
| 80 Cart canopy | rain hood for a hand truck, 0.54 m | canopy with a folding wing, 2.71 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0861_DoorstepCrates_Apples | primary | 0.62 x 0.4 x 0.58 | one-off | 16,914 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0862_Creels_Stacked | primary | 0.58 x 0.54 x 0.76 | one-off | 33,718 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0863_Steelyard_Stand | primary | 0.43 x 0.25 x 0.57 | one-off | 6,412 | 3 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0863_Steelyard_Beam | companion | 0.61 x 0.23 x 0.36 | one-off | 14,008 | 3 | on the pin of the stand; it swings round the Y axis |
| ORRA-0864_SplintTrug_Fruit | primary | 0.54 x 0.36 x 0.35 | one-off | 15,860 | 2 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0865_BackPannier_Roots | primary | 0.79 x 0.44 x 0.91 | one-off | 26,919 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0866_PedlarPottery_Cloth | primary | 1.21 x 0.81 x 0.27 | one-off | 27,828 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0867_ClothPedlar_PackFrame | primary | 0.48 x 0.42 x 1.06 | one-off | 35,936 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0868_GrainBench_Sacks | primary | 1.07 x 0.73 x 0.49 | one-off | 14,718 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0869_OilCarrier_FourJars | primary | 0.47 x 0.3 x 0.39 | one-off | 11,558 | 3 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0870_HerbHoop_Hanging | primary | 0.68 x 0.68 x 0.91 | one-off | 20,882 | 1 | at the hook it hangs from; everything is below it |
| ORRA-0871_FishPegboard_Wall | primary | 0.86 x 0.15 x 0.51 | one-off | 10,052 | 4 | middle of the board on the wall face (y = 0), room side to -Y (Unreal: +Y) |
| ORRA-0872_StringStar_Stand | primary | 0.27 x 0.27 x 0.69 | one-off | 1,404 | 2 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0872_StringStar_Star | companion | 0.51 x 0.49 x 0.36 | one-off | 21,196 | 2 | on the pin of the stand; it turns round the Z axis |
| ORRA-0873_FlourKeg_Stool | primary | 0.56 x 0.47 x 0.88 | one-off | 10,368 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0874_BreadTray_FoldingStand | primary | 0.64 x 0.44 x 0.91 | one-off | 18,638 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0875_CheeseStand_Turned | primary | 0.4 x 0.44 x 0.22 | one-off | 3,112 | 4 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0875_CheeseStand_Bell | companion | 0.35 x 0.35 x 0.2 | one-off | 3,800 | 3 | middle of the rim it stands on |
| ORRA-0876_BeltTill_Box | primary | 0.42 x 0.25 x 0.08 | one-off | 9,908 | 1 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0876_BeltTill_Lid | companion | 0.24 x 0.14 x 0.01 | one-off | 492 | 1 | middle of the lid underside in the closed position; it slides along +X |
| ORRA-0877_StickPlacards_Block | primary | 0.57 x 0.2 x 0.43 | one-off | 9,508 | 2 | centre of the underside; the front is on -Y (Unreal: +Y) |
| ORRA-0878_UmbrellaTray_Produce | primary | 1.87 x 1.87 x 2.6 | one-off | 28,596 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0879_CoveredTrestle_Night | primary | 1.8 x 1.07 x 0.99 | one-off | 24,954 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0880_HandTruck_RainHood | primary | 0.54 x 0.55 x 0.5 | one-off | 8,816 | 4 | middle between the two pins, on the handle rails 0.98 m above the ground |
| ORRA-1361_ProduceTerrace_TwoSided | primary | 2.44 x 1.47 x 2.35 | one-off | 97,910 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1362_HerringBaskets_Skid | primary | 1.6 x 1.29 x 0.92 | one-off | 71,564 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1363_PlatformScale_Body | primary | 1.02 x 1.03 x 1.28 | one-off | 14,460 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1363_PlatformScale_Arm | companion | 0.77 x 0.1 x 1.05 | one-off | 4,780 | 4 | on the pin of the column; it swings round the Y axis |
| ORRA-1364_BasketRack_GreenIron | primary | 2.14 x 1.02 x 1.71 | one-off | 77,338 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1365_RootHamper_Trolley | primary | 1.41 x 1 x 1.08 | one-off | 42,632 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1366_PotteryRack_TwoSided | primary | 2.32 x 0.65 x 2 | one-off | 71,168 | 1 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1367_ClothGantry_GreenIron | primary | 2.79 x 1.11 x 2.43 | one-off | 53,304 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1368_SackStore_Stack | primary | 1.87 x 1.45 x 1.28 | one-off | 37,934 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1369_OilCradles_Stand | primary | 2.26 x 0.92 x 0.73 | one-off | 13,660 | 7 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1369_OilCradles_Jar | companion | 0.78 x 0.49 x 0.75 | one-off | 4,880 | 5 | on the axis of the two iron pins; it tips round the X axis, neck towards -Y |
| ORRA-1370_HerbGrid_Ceiling | primary | 2.11 x 1.22 x 1.22 | one-off | 67,269 | 3 | on the ceiling between the two plates; everything is below it |
| ORRA-1371_FishPress_Stack | primary | 2.24 x 1.12 x 0.98 | one-off | 38,820 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1372_FruitGarlands_Stand | primary | 2.46 x 1 x 2.12 | one-off | 86,434 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1373_FlourCask_SlideGate | primary | 0.94 x 1.57 x 1.92 | one-off | 17,194 | 10 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1374_BreadCart_Steps | primary | 2.27 x 1.21 x 1.58 | one-off | 47,192 | 7 | centre of the box at ground level; the front is on -Y (Unreal: +Y), the handles point to +X |
| ORRA-1375_CheeseWall_Table | primary | 2.1 x 1.23 x 1.94 | one-off | 63,680 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1376_CashDesk_Grille | primary | 1.25 x 0.76 x 1.63 | one-off | 26,558 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1376_CashDesk_Drawer | companion | 0.46 x 0.44 x 0.12 | one-off | 9,776 | 4 | middle of the closed front; it slides along +Y by up to 0.30 m (Unreal: -Y) |
| ORRA-1377_PriceBoard_TwelveSlates | primary | 2.46 x 1.1 x 2.56 | one-off | 34,472 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1378_ButterflyStall_LongTable | primary | 4.11 x 2.64 x 2.63 | one-off | 98,948 | 10 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1379_DoubleStall_Closed | primary | 5.32 x 2.49 x 2.99 | one-off | 62,330 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1380_DrayCanopy_FoldingWing | primary | 2.71 x 2.02 x 1.8 | one-off | 25,032 | 8 | middle of the cart bed, on its boards (0.86 m above the ground on the long dray) |

### Notes per asset

* **ORRA-0861_DoorstepCrates_Apples**: Doorstep sale from two boxes: the lower one lies on its long side and holds onions behind a strip of board, the upper one leans on a wedge board and shows 24 apples in rows on straw; two are sold. Rope grips, a small slate with an apple and four strokes.
* **ORRA-0862_Creels_Stacked**: Two pot-bellied fisher's creels on top of each other. The lower one is shut, the lid of the upper one stands open: three sea fish and a small deep-bodied one on wet weed. Leather hinges, straps with buckle.
* **ORRA-0863_Steelyard_Stand**: Table stand of a wooden steelyard: foot, turned post, carved arm with a brass brace and fork. The beam with basket and sliding weight is a separate mesh, its origin sits on the pin (beam_pivot). Three brass weights and a slate with a pear.
* **ORRA-0863_Steelyard_Beam**: Beam of the steelyard with brass pins as marks, a woven load basket with pears on three cords and a sliding brass weight. It hangs level at 0 degrees; about 8 degrees either way are free.
* **ORRA-0864_SplintTrug_Fruit**: Trug of bent split boards on two runners with a flat bow handle: pears on one side, plums and small green apples on the other, paper between them. Not woven, unlike the willow basket of the first set.
* **ORRA-0865_BackPannier_Roots**: Pannier to carry on the back, flat behind, with two leather straps: turnips and potatoes heaped on straw, leeks standing at the back, three beets tied to the side.
* **ORRA-0866_PedlarPottery_Cloth**: A pedlar's pottery on a striped cloth on the ground, 1.2 x 0.8 m: jugs, nested bowls, plates stacked and standing on edge in a straw-lined crate, cups. Slate with a jug and six strokes.
* **ORRA-0867_ClothPedlar_PackFrame**: Carrying frame of a cloth pedlar set down on its own feet: six folded lengths strapped to the ledge, six ribbon rolls with loose ends on a bar, shoulder straps at the back.
* **ORRA-0868_GrainBench_Sacks**: Low bench with three open sacks of peas, red lentils and wheat, a carved scoop, and two full sacks lying on each other behind it. On top a corn measure with its strike board.
* **ORRA-0869_OilCarrier_FourJars**: Carrier with a round grip and four partitions for small oil jars with two ears, two of them with a tied cloth cap; copper funnel and a folded wiping cloth beside it.
* **ORRA-0870_HerbHoop_Hanging**: Wooden hoop on three cords: nine bundles of green, purple, broad-leaved and dry herbs around a plait of garlic. Hangs from one hook; needs 0.90 m below it.
* **ORRA-0871_FishPegboard_Wall**: Board with four turned pegs for a house wall: three fans of dried fish tied at the tails, a knife on a leather loop and a blank tag. The fish hang down 0.44 m below the board.
* **ORRA-0872_StringStar_Stand**: Crossed foot and turned post with an iron pin on top. The six-armed star with the fruit strings is a separate mesh that turns on the pin (star_pivot).
* **ORRA-0872_StringStar_Star**: Star of six arms, each with a loop of dried fruit: apple slices, figs, apricots, plums. Turns freely; the lowest fruit stays 5 cm above the feet of the stand.
* **ORRA-0873_FlourKeg_Stool**: Flour keg on a three-legged stool, front half of the lid folded back on its hinges, wooden scoop in the flour. A bentwood sieve leans against a leg of the stool, two filled paper bags stand ready.
* **ORRA-0874_BreadTray_FoldingStand**: Neck tray of a bread seller set down on a folding stand: fifteen rolls, two plaited loaves, three rings and one large loaf on a striped cloth. The leather neck strap falls in front; slate with a loaf.
* **ORRA-0875_CheeseStand_Turned**: Turned cheese stand with a washed-rind wheel, one wedge cut out and lying beside it, knife in front. The glass bell is a separate mesh with its origin in the middle of the rim (bell_seat).
* **ORRA-0875_CheeseStand_Bell**: Glass bell with a brass knob for the cheese stand; 0.17 m inside radius. Uses the glass slot (see UNREAL_IMPORT.md, section 4c).
* **ORRA-0876_BeltTill_Box**: Small money box on a belt: four coin compartments with 40 coins in three metals, a long one with notched tally sticks. The lid is a separate mesh that slides out towards +X in its groove (lid_slide). The coins show a plain ring only.
* **ORRA-0876_BeltTill_Lid**: Sliding lid of the belt money box with a finger strip and one inlaid brass wave. Travel 0.23 m.
* **ORRA-0877_StickPlacards_Block**: Grooved oak block with five price sticks: chalk pictures of carrot, eggs, pear, cheese and fish with strokes for the price, no letters or figures. Chalk box and wiping cloth.
* **ORRA-0878_UmbrellaTray_Produce**: Sloping produce tray on two saw-horses under a market umbrella in striped and plain cloth: tomatoes, carrots, cabbage and lettuce. The umbrella stands in its own iron foot; its edge is 2.10 m above the ground.
* **ORRA-0879_CoveredTrestle_Night**: Trestle table closed for the night: one canvas over table and goods, which show only as bulges, held by three ropes with a stone at each end. The cloth ends 0.30 m above the ground; the goods below it are not modelled.
* **ORRA-0880_HandTruck_RainHood**: Folding rain hood for the hand truck ORRA-0901: three hoops on two clamps, striped cloth with a scalloped front edge and a short back curtain. Put it at (-0.0195, 0, 0.98) m on the hand truck; +X is the load side. It covers a load up to about 0.95 m high.
* **ORRA-1361_ProduceTerrace_TwoSided**: Communal produce stand of green angle iron, open to both sides: twelve crates lie loosely on two sloping rows a side, soft fruit in splint punnets on the ridge, price slates to the front and the back, two enamel lamps above.
* **ORRA-1362_HerringBaskets_Skid**: Seven round herring baskets on a drained timber skid: three below, two on planks across their rims, one of them under a tied cover; in front an open one and one tipped forward on a block. Fish lie on crushed ice.
* **ORRA-1363_PlatformScale_Body**: Platform scale for sacks and crates: board floor 0.93 x 0.75 m, 0.17 m high, on an oak frame with small iron wheels, boarded column with weights and slate, push bar behind. The arm is a separate mesh with its origin on the pin (arm_pivot).
* **ORRA-1363_PlatformScale_Arm**: Arm of the platform scale: notched brass rule, sliding weight, plate with two weights at the end, draw rod down to the platform. Level at 0 degrees; 1.5 degrees either way are free inside the guide ring.
* **ORRA-1364_BasketRack_GreenIron**: Fruit stand of bowed green iron: eight round splint baskets hang tilted in iron rings, nine punnets of soft fruit on the shelf above, four price slates. The stand is meant to back onto a wall or a second one.
* **ORRA-1365_RootHamper_Trolley**: Big wicker hamper on a push trolley: turnips on one side, potatoes on the other, leeks standing between two boards, bunches of beet and carrot tied to the rim. Wheels do not turn.
* **ORRA-1366_PotteryRack_TwoSided**: Pottery stand open to both sides, 2.3 m long and 2.0 m high: store jars on the ground, three shelves with bowls, crocks, jugs, bottles, cups and plates in terracotta, blue and cream glaze, plates leaning on a rail, cups on brass hooks. Front and back carry different goods.
* **ORRA-1367_ClothGantry_GreenIron**: Cloth gantry of green iron for two or three sellers: nine lengths thrown over two rails, sixteen rolls in troughs, a measuring stick at the end. Both sides are finished.
* **ORRA-1368_SackStore_Stack**: Sack store of the grain sellers: twelve sacks in three layers laid crosswise on a timber floor, two more on top, five open sacks on a step in front, measures, rope and sack hook on a rail behind.
* **ORRA-1369_OilCradles_Stand**: Oil seller's stand: three cradles with iron bearings, copper drip trough with spout and measuring can, low shelf with bottles and jugs behind. The jars are separate meshes that tip forward round the X axis (jar_1 to jar_3).
* **ORRA-1369_OilCradles_Jar**: Oil jar for the tilting cradle: belly ring with two pins, iron shoe with a grip at the foot, wooden stopper on a cord. Upright at 0 degrees; it can tip forward by 75 degrees before the neck reaches the trough.
* **ORRA-1370_HerbGrid_Ceiling**: Drying grid of the herb sellers, 2.1 x 1.2 m, on chains from two ceiling plates: twenty-one bundles of herbs, two plaits of garlic and two strings of peppers. The lowest leaves hang 1.22 m under the ceiling: use it from 3.35 m room height if people walk below it.
* **ORRA-1371_FishPress_Stack**: Press stack of split dried fish: 143 fish laid like spokes, every third one with the tail outwards, a board and three roped stones on top. Beside it a bench with three roped packs and a slate. The middle of the stack is not modelled fish.
* **ORRA-1372_FruitGarlands_Stand**: Stand for dried fruit: seven garlands in deep loops on two rails, four sloping trays with loose apple slices, figs, apricots and plums below. No fruit rests on the sellers' side.
* **ORRA-1373_FlourCask_SlideGate**: Common flour cask of the bakers: it stands on a timber frame, an iron chute with a wooden slide gate fills a sack that hangs on four hooks. Three steps at the back for refilling.
* **ORRA-1374_BreadCart_Steps**: Bread cart with three cloth-covered steps: large loaves and rolls in front, round and plaited loaves in the middle, ring loaves and a basket of long loaves at the back. Two spoked wheels and a leg; the wheels do not turn.
* **ORRA-1375_CheeseWall_Table**: Cheese seller's wall: three rows of wheels standing on edge, big wheels lying at the bottom, cutting table in front with a wire cutter on a round board and three cheeses on paper. Table and rack are one mesh.
* **ORRA-1376_CashDesk_Grille**: Pay desk of the market hall, customers stand at the front: panelled front with a foot rail, arched brass grille with a gap for the money, pay dish, coin tray, blank account book, lamp and bell. The drawer on the seller's side is a separate mesh.
* **ORRA-1376_CashDesk_Drawer**: Drawer of the pay desk with four coin compartments and two tied purses behind.
* **ORRA-1377_PriceBoard_TwelveSlates**: Market price board: twelve slates with chalk pictures and strokes instead of words and figures, each on two brass hooks; copper roof, two lamps, chalk shelf. The lamps have 2.10 m of clear height. The back is plain board.
* **ORRA-1378_ButterflyStall_LongTable**: Long market table for two sellers under a butterfly roof: both canvas wings slope to a copper gutter in the middle, a chain leads the rain into a tub. Ten bins of vegetables, five on each side. Clear height under the edge 2.40 m.
* **ORRA-1379_DoubleStall_Closed**: Closed double stall, 5.0 x 1.9 m, for two sellers: hipped canvas roof in a cream and a striped half, walls rolled down and laced at the corners and in the middle, eight straps with iron weights. Nothing is modelled inside; the collision is closed.
* **ORRA-1380_DrayCanopy_FoldingWing**: Market canopy for the long four-person dray (ORRA-1401): three iron bows inside the side boards carry a striped vault, a wing folds out over the buyers on the front side, a curtain is rolled up at the back. Clear height under the wing 2.15 m above the ground.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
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
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GrainHeap | 0.2 | 1024 px |  |
| M_BM_GrainHeap_Green | 0.2 | 1024 px | 0.62 x 0.92 x 0.52, everywhere |
| M_BM_GrainHeap_Red | 0.2 | 1024 px | 1.05 x 0.52 x 0.36, everywhere |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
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
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_WrapPaper | 0.5 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 19 passed clean, 28 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0861_DoorstepCrates_Apples: texel_density: M_BM_FoodSkins: 2.33x the density its 1.0 m tile implies; M_BM_RopeFibre: 2.89x the density its 0.125 m tile implies
* ORRA-0862_Creels_Stacked: texel_density: M_BM_FishSkins: 6.24x the density its 1.0 m tile implies
* ORRA-0863_Steelyard_Beam: texel_density: M_BM_RopeFibre: 5.71x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.18x the density its 1.0 m tile implies
* ORRA-0864_SplintTrug_Fruit: texel_density: M_BM_FoodSkins: 3.39x the density its 1.0 m tile implies
* ORRA-0865_BackPannier_Roots: texel_density: M_BM_FoodSkins: 2.14x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.86x the density its 0.125 m tile implies
* ORRA-0868_GrainBench_Sacks: texel_density: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies
* ORRA-0869_OilCarrier_FourJars: texel_density: M_BM_RopeFibre: 5.48x the density its 0.125 m tile implies
* ORRA-0870_HerbHoop_Hanging: texel_density: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.89x the density its 1.0 m tile implies
* ORRA-0871_FishPegboard_Wall: texel_density: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 3.44x the density its 1.0 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-0872_StringStar_Star: texel_density: M_BM_RopeFibre: 6.16x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.61x the density its 1.0 m tile implies
* ORRA-0874_BreadTray_FoldingStand: texel_density: M_BM_RopeFibre: 5.81x the density its 0.125 m tile implies
* ORRA-0878_UmbrellaTray_Produce: texel_density: M_BM_FoodSkins: 2.94x the density its 1.0 m tile implies; M_BM_RopeFibre: 5.79x the density its 0.125 m tile implies
* ORRA-0879_CoveredTrestle_Night: texel_density: M_BM_RopeFibre: 3.2x the density its 0.125 m tile implies
* ORRA-0880_HandTruck_RainHood: texel_density: M_BM_RopeFibre: 3.74x the density its 0.125 m tile implies
* ORRA-1361_ProduceTerrace_TwoSided: texel_density: M_BM_FoodSkins: 2.22x the density its 1.0 m tile implies
* ORRA-1362_HerringBaskets_Skid: texel_density: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies; M_BM_FishSkins: 4.45x the density its 1.0 m tile implies
* ORRA-1364_BasketRack_GreenIron: texel_density: M_BM_FoodSkins: 2.39x the density its 1.0 m tile implies; M_BM_RopeFibre: 5.16x the density its 0.125 m tile implies
* ORRA-1365_RootHamper_Trolley: texel_density: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies
* ORRA-1368_SackStore_Stack: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-1369_OilCradles_Jar: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-1370_HerbGrid_Ceiling: texel_density: M_BM_RopeFibre: 4.32x the density its 0.125 m tile implies; M_BM_FoodSkins: 3x the density its 1.0 m tile implies
* ORRA-1371_FishPress_Stack: texel_density: M_BM_RopeFibre: 3.01x the density its 0.125 m tile implies
* ORRA-1372_FruitGarlands_Stand: texel_density: M_BM_RopeFibre: 5.43x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.58x the density its 1.0 m tile implies
* ORRA-1375_CheeseWall_Table: texel_density: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies
* ORRA-1376_CashDesk_Drawer: texel_density: M_BM_RopeFibre: 5.27x the density its 0.125 m tile implies
* ORRA-1378_ButterflyStall_LongTable: texel_density: M_BM_RopeFibre: 4.45x the density its 0.125 m tile implies
* ORRA-1379_DoubleStall_Closed: texel_density: M_BM_RopeFibre: 3x the density its 0.125 m tile implies
* ORRA-1380_DrayCanopy_FoldingWing: texel_density: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Tinted materials without their own textures.** Seven materials use the textures of another one with a colour multiplier. The FBX files name them, the multiplier is not in the file:

| Material | Textures of | Multiplier (linear R, G, B) |
|---|---|---|
| `M_BM_FishSkins_Smoked` | `M_BM_FishSkins` | 1.35, 1.00, 0.52 |
| `M_BM_GrainHeap_Red` | `M_BM_GrainHeap` | 1.05, 0.52, 0.36 |
| `M_BM_GrainHeap_Green` | `M_BM_GrainHeap` | 0.62, 0.92, 0.52 |
| `M_BM_LinenOat_Sage` | `M_BM_LinenOat` | 0.49, 0.60, 0.63 |
| `M_BM_LinenOat_Slate` | `M_BM_LinenOat` | 0.34, 0.47, 0.56 |
| `M_BM_LinenOat_Ochre` | `M_BM_LinenOat` | 0.90, 0.62, 0.30 |
| `M_BM_LeatherTan_Dark` | `M_BM_LeatherTan` | 0.62, 0.52, 0.46 |
* **Lamp bulbs** (`1361`, `1376`, `1377`) use `M_BM_LampGlow`: emissive colour, about 6 to 10. Real light comes from a spot or point light; for `1361` the light points are in the manifest.
* **Glass:** the bell `0875` uses `M_BM_PaneGlass`, the lantern of `1380` `M_BM_LampGlass`: Translucent or Masked, whichever the project uses for windows (`UNREAL_IMPORT.md`, section 4c).
* **Leaves** use `M_BM_FoliageAtlas` (Opaque, two-sided; the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed), the same as in the plant sets.
* **Cloth** has a thickness of 3 to 4 mm and needs no two-sided material.
* **Chalk pictures** are thin raised strokes of `M_BM_PaintBoneWhite` on the slate material `M_BM_StovePolish`: goods and tally strokes, no letters or figures.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show nine market places with the finished
meshes; walls, paving, beams and plain tables are stand-ins and not part of the delivery. The hand truck and the long dray belong to Batch_024.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the market places (two of them also need `Batch_024.blend`, otherwise they are drawn without the cart), `python fit_test.py` the test of the moving
parts, `python Batch_038/loose_parts.py` from the repository root the search for parts that hang free in the air.

## Tests
* **Re-import:** all 47 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Moving parts and vehicles:** `validation/fit_report.json` lists contacts over the whole movement, the seat of `0880` and `1380` on the vehicles of Batch_024 and the clear heights.
* **Loose parts:** gaps between a part and what carries it were measured and closed. Fruit in a heap, coins and rolled goods still lie up to
  12 mm apart in places, hidden inside the heap. Things that stand freely on the ground or a table (the rain tub of `1378`, the umbrella of `0878` in its foot) are not joined to the rest.

## Decisions for the project
* **Coins** show a plain ring, account book and tags are blank, prices are strokes. Replace them if the project has a currency or signs of its own.
* **Food** is ordinary produce without special names. Nothing here says what grows or is eaten in the story beyond the catalog rows.

## Known weak points
* Nothing here has been seen in Unreal.
* **Heavy pieces.** Our aim is 60,000 triangles for a large piece. Nine market pieces lie above it because the goods are modelled: `1361` and `1378` about 98,000, `1372` 86,000, `1364` 77,000, `1362` and `1366` 71,000, `1370` 67,000; `1375` and `1379` are just
  above. Use Nanite, or a reduced LOD for distance. No LODs were made by hand.
* **Goods are part of each mesh** and cannot be picked up one by one. For an empty stall the goods would have to be removed in Blender.
* **`1371` press stack:** the middle of the stack is a plain drum; it would show if the board were lifted.
* **`1379` closed stall:** nothing is modelled inside, and the walls do not open. It is a night state, not a stall that opens.
* **`0879` covered table:** the bulges are cloth only, there is nothing below.
* **Wheels** of `1363`, `1365` and `1374` do not turn.
* **Canopy `1380`:** the feet and clamps touch the side boards of the dray and cut up to a few millimetres into them, as clamps do. With another cart they would have to be moved.
* **Rope and fruit textures** are finer than the usual texel density (up to six times); this costs nothing but can shimmer at a distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0868_GrainBench_Sacks` and `1368_SackStore_Stack`: the necks of the tied sacks are closed. Origin, size, connection points, collision and material names are unchanged.
