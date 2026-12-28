# Batch_028 - Kitchen, bakery and dining: cottage and bakery versions

Catalog rows **ORRA-0781 to ORRA-0800** (variant V2, compact cottage form) and **ORRA-1281 to ORRA-1300** (variant V3, larger bakery or communal form): 40 assets and one companion piece.
They are the small and the large sister of the kitchen set `ORRA-0281` to `0300` (Batch_010).

None is a scaled copy. The cottage pieces save space: they hang on the wall, fold, or stand in a corner. The large ones are worked by several people at once: two oven mouths, a hearth for a hall,
a bench with dough troughs, a rack on the ceiling, a table for sixteen to eighteen. The set follows the project owner's kitchen picture (stove with arched door and copper flue, green cupboard
with brass cup pulls, bracket shelves with jars, jug and trailing plant, cut bread on a board) and the wash trough with copper pipe, red hand wheel and brass taps from the street picture.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor:** z = 0 is the floor. Pieces for a wall have their back at y = 0 and open to -Y (Unreal: +Y).
* **Free-standing pieces with a back** (`0781`, `0784`, `1281`) have the pivot in the middle; the distance to the wall is in the asset table.
* **Table pieces** stand on z = 0, their own underside.
* **Hanging pieces:** fixing heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0789` peg rail with shelf | 1.65 m |
| `0797` food safe | 1.0 m |
| `0798` two bracket shelves | 1.35 m |
| `1289` ceiling rack | ceiling height; its lowest point hangs 1.55 m below |
| `1298` spice wall | 0.8 m |

## Pieces that go together
* **Small bread oven `0782`:** the mouth stands on the inner face of the kitchen wall, the bulge on the outer face at the same x. No hole in the wall is needed.
* **Bench and board:** the long kneading board `1286` lies on the bench `1284` with its lip over the front edge; the carry board `1288` lies across it.
* **Cauldron and paddle:** `1295` fits the cauldron `1290`.
* **Rack over island:** `1289` over `1285`, ceiling 3.0 m or higher.
* **Pantry wall `1297`:** the sides are plain, so two stand side by side. Module 2.77 m over the top moulding.

## Light
The fires (`M_BM_LampGlow`) are emissive. `fire` points in the manifest (`snap.connections`) are places for one warm point light each: `0781`, `0783`, `1281`, `1282`, `1283`, `1290`.

## Sizes
| Row | Cottage (V2) | Bakery and hall (V3) |
|---|---|---|
| 81 Stove | corner stove, arched glazed door, 0.60 m | range with six plates, boiler and copper hood, 2.72 m |
| 82 Bread oven | bulge outside, mouth inside | roofed stone oven with two mouths, 4.0 x 2.9 m |
| 83 Hearth | tiled arch with fire basket, 1.02 m | hall fireplace with ceramic columns, 3.0 m |
| 84 Counter | green cupboard with kneading slide | bench with two dough troughs and rack, 3.2 m |
| 85 Stone counter | slab on wall brackets, 1.1 m | free island on four piers, 2.8 m |
| 86 Kneading board | round, 46 cm | for three bakers, 1.8 m |
| 87 Rolling pin | tapered, no grips, 43 cm | roller on a cradle, 1.03 m |
| 88 Bread | half a loaf, slice, three rolls | sixteen loaves on a carry board, 2.3 m |
| 89 Pan rack | peg rail with shelf, 0.82 m | oval rack on ceiling chains, 1.56 m |
| 90 Cooking pot | 1.5 litres with bail and trivet | 100 litres on an iron stand, with tap |
| 91 Kettle | two cups, side grip | tea urn, 20 litres, two taps |
| 92 Mortar | hand size, 12 cm | on the floor, pestle guided by a post, 2.0 m |
| 93 Mixing bowl | batter bowl with handle, 22 cm | dough basin with lugs, 59 cm |
| 94 Dish | small fluted dish, 21 cm | oval platter with grips, 67 cm |
| 95 Spoon | tasting spoon with hook, 22 cm | stirring paddle, 1.34 m |
| 96 Cutting board | herb board with rocker knife | bread station with crumb grid and saw |
| 97 Pantry | food safe on the wall | wall of three bays, 2.7 x 2.36 m |
| 98 Spices | two bracket shelves | 24 drawers and about 60 jars, 1.8 m |
| 99 Table | gate-leg table, one leaf up | hall table, 4.8 m |
| 00 Basin | copper bowl in a wall shelf | stone trough with two basins, 2.4 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0781_CornerStove_ArchedDoor | primary | 0.64 x 0.54 x 2.42 | one-off | 9,706 | 2 | centre at floor level; the door is on -Y (Unreal: +Y), the wall stands 0.27 m behind the pivot |
| ORRA-0782_OvenBulge_SlateCone | primary | 2.13 x 0.99 x 2.58 | one-off | 11,448 | 2 | on the outer wall face (y = 0) at ground level, middle of the bulge |
| ORRA-0782_OvenBulge_MouthFront | companion | 1.24 x 0.34 x 0.85 | one-off | 5,320 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level |
| ORRA-0783_TiledArch_FireBasket | primary | 1.14 x 0.35 x 1.16 | one-off | 15,964 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level, middle of the opening |
| ORRA-0784_GreenCupboard_KneadingSlide | primary | 1.03 x 0.74 x 0.9 | one-off | 7,472 | 2 | centre at floor level; doors on -Y (Unreal: +Y), the back stands 0.25 m behind the pivot |
| ORRA-0785_WallSlab_IronBrackets | primary | 1.1 x 0.5 x 0.94 | one-off | 10,268 | 4 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level |
| ORRA-0786_RoundBoard_RimAndScraper | primary | 0.46 x 0.58 x 0.08 | one-off | 1,636 | 1 | centre; it rests on the table on two battens, the rim is at the back (+Y) |
| ORRA-0787_TaperedPin_LeatherLoop | primary | 0.52 x 0.06 x 0.04 | one-off | 3,600 | 1 | centre of the resting line; the pin lies along X |
| ORRA-0788_CutLoaf_SmallBoard | primary | 0.57 x 0.5 x 0.18 | one-off | 8,292 | 2 | centre of the base, resting on a table |
| ORRA-0789_PegRail_NarrowShelf | primary | 0.82 x 0.15 x 0.56 | one-off | 14,012 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), middle of the peg rail; hang it at 1.65 m |
| ORRA-0790_SmallPot_BailHandle | primary | 0.23 x 0.23 x 0.19 | one-off | 3,876 | 1 | centre of the base, resting on a table |
| ORRA-0791_OneCupKettle_SideGrip | primary | 0.26 x 0.21 x 0.15 | one-off | 3,568 | 3 | centre of the bottom; the spout points to -Y, the grip to +X |
| ORRA-0792_HandMortar_PouringLip | primary | 0.18 x 0.16 x 0.08 | one-off | 2,478 | 1 | centre of the base, resting on a table |
| ORRA-0793_BatterBowl_LoopHandle | primary | 0.29 x 0.25 x 0.18 | one-off | 6,488 | 2 | centre of the base, resting on a table; the lip is on +X, the handle on -X |
| ORRA-0794_ShellDish_FlutedRim | primary | 0.21 x 0.21 x 0.05 | one-off | 2,944 | 1 | centre of the base, resting on a table |
| ORRA-0795_TastingSpoon_HookEnd | primary | 0.22 x 0.04 x 0.03 | one-off | 1,856 | 2 | under the handle, resting on the table; the bowl points to +X |
| ORRA-0796_HerbBoard_RockerKnife | primary | 0.41 x 0.23 x 0.05 | one-off | 4,905 | 2 | centre of the base, resting on a table |
| ORRA-0797_HangingSafe_LatticeDoor | primary | 0.69 x 0.36 x 0.8 | one-off | 13,416 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y), middle of the lower edge; hang it at 1.0 m |
| ORRA-0798_BracketShelves_SpiceJars | primary | 1.06 x 0.31 x 0.85 | one-off | 26,099 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), middle of the lower shelf, on its top face; hang it at 1.35 m |
| ORRA-0799_DropLeafTable_GateLeg | primary | 1.02 x 0.73 x 0.75 | one-off | 6,036 | 5 | centre of the fixed middle part at floor level; the raised leaf is on -Y (Unreal: +Y) |
| ORRA-0800_WallBasin_CopperBowl | primary | 0.66 x 0.44 x 1.44 | one-off | 8,492 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level |
| ORRA-1281_BakeryRange_CopperHood | primary | 2.72 x 1.06 x 3.03 | one-off | 32,290 | 6 | centre at floor level; doors on -Y (Unreal: +Y), the back stands 0.46 m behind the pivot |
| ORRA-1282_TownOven_TwoMouths | primary | 4.48 x 4.31 x 4.05 | one-off | 56,938 | 5 | centre of the stone body at ground level; the mouths are on -Y (Unreal: +Y) |
| ORRA-1283_HallHearth_CeramicColumns | primary | 3.07 x 0.92 x 3.01 | one-off | 28,676 | 5 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level, middle of the opening |
| ORRA-1284_BakeryBench_DoughTroughs | primary | 3.71 x 0.94 x 2.03 | one-off | 64,000 | 8 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-1285_StoneIsland_FourPiers | primary | 2.81 x 1.25 x 0.92 | one-off | 24,964 | 6 | centre at floor level, open on both long sides |
| ORRA-1286_LongBoard_ThreeRims | primary | 1.8 x 0.68 x 0.16 | one-off | 4,420 | 2 | centre; it rests on a table or bench on three battens, the front lip hangs over the edge on -Y |
| ORRA-1287_DoughRoller_OnCradle | primary | 1.03 x 0.23 x 0.18 | one-off | 3,712 | 4 | centre of the cradle, resting on the table; the roller lies along X |
| ORRA-1288_CarryBoard_SixteenLoaves | primary | 2.33 x 0.53 x 0.28 | one-off | 30,324 | 2 | centre of the base, resting on a table or on two trestles |
| ORRA-1289_OvalRack_CeilingChains | primary | 1.6 x 0.71 x 1.53 | one-off | 36,784 | 2 | under the ceiling, in the middle between the two iron plates |
| ORRA-1290_StockCauldron_IronStand | primary | 0.82 x 0.92 x 1.02 | one-off | 9,364 | 2 | centre of the stand at floor level; the tap is on -Y (Unreal: +Y) |
| ORRA-1291_TeaUrn_TwoTaps | primary | 0.41 x 0.5 x 0.64 | one-off | 9,548 | 3 | centre of the base, resting on a table or counter; the taps are on -Y (Unreal: +Y) |
| ORRA-1292_FloorMortar_GuidedPestle | primary | 0.86 x 0.89 x 2.01 | one-off | 20,296 | 6 | centre of the mortar at floor level, worked from -Y (Unreal: +Y) |
| ORRA-1293_DoughBasin_TwoLugs | primary | 0.7 x 0.59 x 0.25 | one-off | 7,852 | 4 | centre of the base, resting on a table |
| ORRA-1294_FishPlatter_OvalLugs | primary | 0.76 x 0.41 x 0.06 | one-off | 6,564 | 1 | centre of the base, resting on a table |
| ORRA-1295_StirPaddle_BrassShoe | primary | 1.46 x 0.13 x 0.05 | one-off | 4,512 | 2 | middle of the paddle, lying on a surface |
| ORRA-1296_BreadBoard_CrumbTrough | primary | 0.89 x 0.5 x 0.19 | one-off | 7,904 | 2 | centre of the base, resting on a table |
| ORRA-1297_PantryWall_ThreeBays | primary | 2.77 x 0.55 x 2.34 | one-off | 106,910 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level |
| ORRA-1298_SpiceWall_DrawersAndJars | primary | 1.84 x 0.23 x 1.4 | one-off | 48,712 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), underside of the drawers; hang it about 0.80 m above the floor |
| ORRA-1299_HallTable_EighteenSeats | primary | 4.8 x 0.96 x 0.76 | one-off | 6,204 | 5 | centre at floor level, long side along X |
| ORRA-1300_WashTrough_CopperPipe | primary | 2.78 x 0.64 x 2.3 | one-off | 22,566 | 6 | on the wall face (y = 0), room side to -Y (Unreal: +Y), floor level |

### Notes per asset

* **ORRA-0781_CornerStove_ArchedDoor**: Small cast stove for a cottage corner, 0.60 x 0.49 m, hob at 0.76 m, with an arched glazed door and a copper flue of 13 cm to 2.42 m. Burning logs show behind the glass (emissive slot). One cooking ring. Modelled after the kitchen concept picture; the first version ORRA-0281 is a wide range with oven.
* **ORRA-0782_OvenBulge_SlateCone**: Back of a small bread oven that bulges out of a cottage wall: half round of rubble stone, 1.95 m wide and 0.95 m deep, with a slate cone and a copper smoke pipe. The iron door at the foot empties the ash. No hole in the wall is needed; OvenBulge_MouthFront is the matching front for the kitchen side of the same wall.
* **ORRA-0782_OvenBulge_MouthFront**: Kitchen side of the small bread oven: brick arch, iron door 0.50 m wide (closed), stone shelf at 0.94 m on two corbels, soot above the mouth. Stands in front of the wall, no hole needed.
* **ORRA-0783_TiledArch_FireBasket**: Tiled chimney front for a bedroom or a small parlour, 1.02 m wide and 1.16 m high: cast iron arch with a fire basket, glazed tiles with raised petals in every second one, a narrow oak shelf on two corbels. Stands in front of the wall, no hole needed. About half the size of ORRA-0283, which has a square opening and a stone hearth for cooking.
* **ORRA-0784_GreenCupboard_KneadingSlide**: Painted kitchen cupboard, 1.03 x 0.53 m, worktop at 0.90 m, with a wide drawer on two brass cup pulls, two doors and a kneading slide pulled out 0.24 m below the top. Doors and drawer are closed and fixed. Modelled after the kitchen concept picture; replaces the 1.9 m bench ORRA-0284 in a small house.
* **ORRA-0785_WallSlab_IronBrackets**: Stone worktop hung on the wall, 1.10 x 0.50 m, top at 0.90 m, on two green iron brackets with scrolls. A striped curtain on a brass rod hides half of the space below; the other half is free for a bucket or a crock. No feet on the floor, unlike the three-pier worktop ORRA-0285.
* **ORRA-0786_RoundBoard_RimAndScraper**: Round board for a small table, 46 cm across, four beech staves on two battens, with a low rim along the back that keeps the flour in and a cord to hang it up. A dough scraper lies on it. The first version ORRA-0286 is a square board that hooks over the table edge.
* **ORRA-0787_TaperedPin_LeatherLoop**: One-piece rolling pin without handles, 43 cm long, 4.3 cm thick in the middle and tapered to both ends, for thin round breads. Two pairs of cut rings and a leather loop at one end. ORRA-0287 has a straight barrel with turned grips.
* **ORRA-0788_CutLoaf_SmallBoard**: Bread for one table: half a loaf with its open crumb and one slice on a small board, three little round loaves stacked behind it, crumbs around. Modelled after the table in the kitchen concept picture. ORRA-0288 is the baker's stack of long loaves.
* **ORRA-0789_PegRail_NarrowShelf**: Peg rail with a narrow shelf, 0.82 m wide: two small copper pans, a sieve, a grater and a ladle on turned pegs, a jug, two bowls and a crock above. Painted wood where ORRA-0289 is a forged iron bar on hooks.
* **ORRA-0790_SmallPot_BailHandle**: Small cast pot for one or two, 19 cm wide, 1.5 litres, with a ring on the lid and a bail handle folded to the back, on its own iron trivet. ORRA-0290 is the seven-litre pot on three cast feet.
* **ORRA-0791_OneCupKettle_SideGrip**: Small copper kettle with a turned wooden side grip, for two cups (0.8 litre), 14 cm high without a bail. The grip stands at a right angle to the spout, so it is poured with a turn of the wrist. ORRA-0291 is the round 2.5-litre kettle with a bail handle.
* **ORRA-0792_HandMortar_PouringLip**: Hand mortar of dark stone, 12 cm across, ribbed outside, with a pouring lip on +X; ground seed inside, the pestle lies in front. Small enough to hold in one hand, ORRA-0292 is the heavy one with four lugs.
* **ORRA-0793_BatterBowl_LoopHandle**: Batter bowl with a loop handle and a long lip, 22 cm across, 1.8 litres, blue-green glaze with two cream lines, and a whisk of peeled twigs. Can be carried and poured with one hand; ORRA-0293 is the wide bowl without a handle.
* **ORRA-0794_ShellDish_FlutedRim**: Small deep dish for jam, olives or one portion, 21 cm across, on a foot ring, with fourteen flutes that run up into a waved rim; blue-green glaze. Stacks every 1.6 cm. ORRA-0294 is the flat 30 cm serving plate.
* **ORRA-0795_TastingSpoon_HookEnd**: Short tasting spoon, 22 cm long over the hook: a round deep bowl and a handle bent into a hook, so that it hangs on the rim of a pot. ORRA-0295 is the long flat serving spoon.
* **ORRA-0796_HerbBoard_RockerKnife**: Small herb board, 41 x 21 cm with one rounded end, a half-moon rocker knife with two grips, chopped herbs and a few whole stems. ORRA-0296 has a ring handle and a straight kitchen knife.
* **ORRA-0797_HangingSafe_LatticeDoor**: Food safe that hangs on the wall, 0.69 x 0.33 m, 0.74 m high: a door of thin crossed laths lets air in and keeps birds out, sloped top so that nothing is left on it, three hooks below. Cheese, bread, a jug and a bowl of plums show through the lattice. The door is closed and fixed. ORRA-0297 is a two-metre cupboard on the floor.
* **ORRA-0798_BracketShelves_SpiceJars**: Two oak shelves on forged brackets, 1.05 m wide, 0.22 m deep: an open row of six spice jars below, with bowls, two small crocks and a copper can; a stoneware jar, a blue-green jug, two jars of preserved fruit and a trailing plant above. Modelled after the kitchen concept picture. ORRA-0298 is a closed rack for twenty jars.
* **ORRA-0799_DropLeafTable_GateLeg**: Gate-leg table for two to four, 1.02 m long: 0.34 m deep when folded, 0.70 m with one leaf up as shown. A turned gate leg swings out below the raised leaf, the other leaf hangs down. ORRA-0299 is the fixed table for ten.
* **ORRA-0800_WallBasin_CopperBowl**: Wall basin, 0.66 x 0.44 m, rim at 0.86 m: a copper bowl let into a stone shelf on two green brackets, brass spout with a small red hand wheel, copper supply pipe from above and a waste bend into the wall; towel ring, dish and soap. Water is its own slot. ORRA-0300 is the stone trough on a wooden stand.
* **ORRA-1281_BakeryRange_CopperHood**: Bakery range for a shared kitchen, 2.72 m wide, hob at 0.86 m: two fire boxes with ash doors, two ovens, a tall warming cupboard with a green door, six rings, a griddle and a 60-litre copper boiler with a tap. A copper hood on two posts carries hanging pans; its flue ends at 3.00 m. Doors are closed and fixed. Passage under the hood is 1.78 m, so people stand in front of it, not under it.
* **ORRA-1282_TownOven_TwoMouths**: Shared oven house for a square or a bakery yard, 4.0 x 2.9 m plus a deep front eave: two mouths 0.66 m wide at 1.0 m, the left one open with a fire at the back, the right one shut with an iron door; two arched wood stores, stone work shelf, clay tile roof on timber brackets, brick chimney with two pots. The mouth is 0.9 m deep and closed behind. ORRA-0282 is the single dome oven.
* **ORRA-1283_HallHearth_CeramicColumns**: Hall fireplace, 3.0 m wide and 3.0 m high, for a dining hall or an inn: opening 1.80 x 1.28 m under a flat arch, two ribbed columns of glazed ceramic drums, a double band of tiles, a plaster hood that narrows upwards. Fire dogs, three logs, glowing coals (emissive slot) and a rake. Stands in front of the wall, no hole needed. ORRA-0283 is the domestic size.
* **ORRA-1284_BakeryBench_DoughTroughs**: Bakery bench for three or four people, 3.20 x 0.94 m, top at 0.90 m, with two dough troughs on the lower shelf (one lidded, one with risen dough) and two rack shelves above for loaves, bowls, crocks and proving baskets; an open flour sack stands at the right end. The worktop itself is left clear. ORRA-0284 is the 1.9 m bench with drawers.
* **ORRA-1285_StoneIsland_FourPiers**: Free-standing work island for a shared kitchen, 2.80 x 1.10 m, top at 0.92 m: three stone slabs with round corners on four eight-sided piers, brass towel rails on both sides, slatted shelf with copper pans, a crock and a basket. People can work all around it; leave 1.0 m free. ORRA-0285 stands against a wall.
* **ORRA-1286_LongBoard_ThreeRims**: Long kneading board for two or three bakers side by side, 1.80 x 0.68 m: raised back, side rims that run down to the front, a lip that hooks over the table edge; dough cutter and flour can on it. Fits on the bench ORRA-1284. ORRA-0286 is the 72 cm board.
* **ORRA-1287_DoughRoller_OnCradle**: Heavy bakery roller for two hands or two people, barrel 62 cm long and 12.4 cm thick on a steel axle with loose turned grips, brass rings at both ends, resting in a wooden cradle, 1.03 m over the grips. The roller and the cradle are one mesh. ORRA-0287 is the 45 cm kitchen pin.
* **ORRA-1288_CarryBoard_SixteenLoaves**: Carrying board for two people, 2.33 m over the handles, with sixteen loaves in two layers on a striped cloth, fresh from the shared oven. Fits across the bench ORRA-1284 or on two trestles. Every loaf is shaped separately. ORRA-0288 is the stack of seven on a small slatted board.
* **ORRA-1289_OvalRack_CeilingChains**: Oval ceiling rack for a shared kitchen, 1.56 x 0.68 m, hanging 1.0 m below the ceiling on four chains: six pans, three ladles, a colander and a plait of garlic on hooks. Lowest point 1.55 m below the ceiling, so hang it over a bench or an island (for example ORRA-1285), not over a walkway, unless the ceiling is higher than 3.6 m. ORRA-0289 is a wall rail.
* **ORRA-1290_StockCauldron_IronStand**: Soup cauldron for a communal meal, about 100 litres, on a three-legged iron stand with a coal pan (emissive slot): 0.66 m across, rim at 0.94 m, brass tap for filling cans, wooden lid in two halves with one pushed back. ORRA-0290 is the seven-litre pot.
* **ORRA-1291_TeaUrn_TwoTaps**: Copper water urn for a tea house or a canteen, about 20 litres, 0.64 m high, with a cast fire base whose slots glow, an inner chimney with a pot rest on top, two brass taps, two side grips and a drip tray. ORRA-0291 is the hand kettle.
* **ORRA-1292_FloorMortar_GuidedPestle**: Standing mortar of dark stone for grain and seed, 0.62 m high, with a long wooden pestle that slides through two iron rings on a post and is lifted with both hands on the cross grip. A basket of grain stands beside it. The pestle is part of the mesh; 2.02 m high in all. ORRA-0292 is the counter size.
* **ORRA-1293_DoughBasin_TwoLugs**: Dough basin for a bakery, 59 cm across and 24 cm high, about 30 litres: bare clay outside, cream glaze and two blue-green rings inside, two strong lugs, a big dough in it and a striped cloth laid over one side. ORRA-0293 is the ribbed 30 cm bowl.
* **ORRA-1294_FishPlatter_OvalLugs**: Oval serving platter for a whole fish or a loaf, 67 x 41 cm plus two grips: cream glaze, a scalloped edge, a painted band of small waves and two rings in blue-green. Empty, so food can be laid on it. ORRA-0294 is the round plate.
* **ORRA-1295_StirPaddle_BrassShoe**: Stirring paddle for the 100-litre cauldron ORRA-1290, 1.34 m long: one piece of oiled wood with a brass edge at the tip, three brass rings on the shaft and a hanging ring with a leather loop. ORRA-0295 is the hand spoon.
* **ORRA-1296_BreadBoard_CrumbTrough**: Bread station for a shop counter or a dining hall, 80 x 46 cm: a grid on the left lets the crumbs fall into the tray, a plain board on the right for the bread saw with its wavy blade; half a loaf with visible crumb, brass grips, leather feet. ORRA-0296 is the plain board.
* **ORRA-1297_PantryWall_ThreeBays**: Pantry wall for a bakery or an inn, 2.70 x 2.36 m, 0.52 m deep below and 0.36 m above: six doors and six drawers with brass cup pulls, two glazed bays with crockery, preserves and bottles, an open middle bay with loaves, cheeses, sacks and baskets. All doors are closed and fixed. ORRA-0297 is the single cabinet.
* **ORRA-1298_SpiceWall_DrawersAndJars**: Spice wall for a bakery, a pharmacy or a shop, 1.80 x 1.42 m: twenty-four drawers with blank paper labels and brass knobs, three shelves with brass rails above, about sixty jars of glass, ceramic, copper and brass, each with its own filling level. ORRA-0298 is the small rack for a kitchen wall.
* **ORRA-1299_HallTable_EighteenSeats**: Long table for a dining hall, 4.80 x 0.96 m, 0.76 m high: seven people on each long side and one or two at the ends. Three shaped trestles joined by one long rail with wedges; every plank is jointed at another place with light wooden keys. The top is empty. Needs 1.0 m free on both sides for benches (ORRA-0299 has the four-seat table).
* **ORRA-1300_WashTrough_CopperPipe**: Wash trough for a shared kitchen or a covered yard, after the street picture: 2.40 x 0.62 m, rim at 0.88 m, two stone basins on two piers, tiled splash back, a copper pipe with three brass taps and a stop valve with a red hand wheel, joined copper waste. The water in both basins is its own slot and stands at two heights. Copper bucket and cloth. ORRA-0300 is the single trough on a wooden stand, ORRA-0800 the wall basin.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrumb | 0.25 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CheeseAtlas | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_FlourHeap | 0.4 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GrainHeap | 0.2 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 28 passed clean, 13 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0782_OvenBulge_MouthFront: pivot: origin is 0.696 m outside the bounds
* ORRA-0785_WallSlab_IronBrackets: pivot: origin is 0.094 m outside the bounds
* ORRA-0786_RoundBoard_RimAndScraper: texel_density: M_BM_RopeFibre: 4.17x the density its 0.125 m tile implies
* ORRA-0792_HandMortar_PouringLip: uv_area: 54 of 2478 triangles (2.18%) have no UV area
* ORRA-0793_BatterBowl_LoopHandle: texel_density: M_BM_RopeFibre: 6.32x the density its 0.125 m tile implies
* ORRA-0796_HerbBoard_RockerKnife: texel_density: M_BM_BarkFissured: 4.45x the density its 1.0 m tile implies
* ORRA-0797_HangingSafe_LatticeDoor: texel_density: M_BM_FoodSkins: 2.99x the density its 1.0 m tile implies
* ORRA-0798_BracketShelves_SpiceJars: texel_density: M_BM_FoodSkins: 5.48x the density its 1.0 m tile implies; M_BM_BarkFissured: 2.11x the density its 1.0 m tile implies
* ORRA-0800_WallBasin_CopperBowl: pivot: origin is 0.282 m outside the bounds
* ORRA-1284_BakeryBench_DoughTroughs: texel_density: M_BM_RopeFibre: 4.95x the density its 0.125 m tile implies
* ORRA-1289_OvalRack_CeilingChains: texel_density: M_BM_FoodSkins: 3.03x the density its 1.0 m tile implies
* ORRA-1295_StirPaddle_BrassShoe: uv_area: 144 of 4512 triangles (3.19%) have no UV area
* ORRA-1297_PantryWall_ThreeBays: texel_density: M_BM_FoodSkins: 4.02x the density its 1.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`, stove door, jars, pantry doors) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these
  meshes or split the glass off.
* **Water** (`0800`, `1300`) is its own slot without texture. Use the water material of the project.
* **Plants** (`0796`, `0798`) use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data; indoors set the wind strength to zero.
* **Bread crumb** (`M_BM_BreadCrumb`) is new in this batch. A little subsurface scattering helps.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes;
walls, floors and ceilings are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 41 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **Food on display** (bread, cheese, preserves, dough, soup, garlic) is neutral. If the people of Orra eat something particular, tell us; the jars, basins and boards stay the same.
* **Tile pattern:** the petals on `0783` and `1283` are plain ornament and mean nothing.
* **Labels** on the spice drawers are blank paper.

## Known weak points
* Nothing here has been seen in Unreal.
* **Doors, drawers, taps and hand wheels do not move.** They are part of one mesh.
* **Contents are part of the mesh:** jars, loaves, pans and cloths cannot be taken away one by one. For loose props use `0790` to `0796`, `1286` to `1288` and `1291` to `1296`.
* **Hall table:** seven people on each long side is close; six sit comfortably.
* **Oven mouths:** the open mouth of `1282` is 0.9 m deep and closed behind; the dome inside is not modelled.
* **The pantry wall has about 107,000 triangles**, most of them in fruit, loaves and jars. Use Nanite for the opaque part, or a reduced LOD.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0783_TiledArch_FireBasket` and `1282_TownOven_TwoMouths`: the sawn ends of the logs show end grain and rings; before, they carried the bark texture. In `1282` the mortar of the four chimney walls no longer shares a plane at the corners. Origin, size, connection points, collision and material names are unchanged.
* `0784_GreenCupboard_KneadingSlide` and `1297_PantryWall_ThreeBays`: a thin loose tongue inside the boards closes the open joints of 4 mm, so no light comes through. Origin, collision and material names are unchanged.
* `0784_GreenCupboard_KneadingSlide`: the boards of the kneading slide lie close together; before, they had gaps of 4 mm. `1298_SpiceWall_DrawersAndJars`: the back now reaches the lowest shelf, so no light comes through under the drawers. Origin, connection points, collision and material names are unchanged.
