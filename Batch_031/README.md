# Batch_031 - Understory: young and full-grown forms

Catalog rows **ORRA-0681 to ORRA-0700** (variant V2, young, single or thinly spread) and **ORRA-1181 to ORRA-1200** (variant V3, full-grown, dense or old): 40 plants and ground covers.
They are the young and the old sister of every plant in the ground-cover set of Batch_007 (`ORRA-0181` to `0200`).

None is a scaled copy. A young plant grows in another place and in another way than an old one, so each piece has its own build: grass in a paving joint and a tussock on a raised foot;
one fern in a wall joint and a fern on its own trunk; three seedlings and a closed meadow. Leaves use the shared atlas of Batch_007, so the sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
* **The light comes from one side, always.** `0692`, `0693`, `0694`, `1192`, `1193` and `1194` turn their flowers a little to local +X. Turn +X towards the fixed sun, with about 20 degrees of freedom.
* **Pivots:** most plants stand on z = 0 with stems 2 to 5 cm deeper. Wall plants (`0685`, `0690`, `0696`, `1196`, `1198`) have the wall face at y = 0, facing -Y (Unreal: +Y). `1188` hangs over the front edge of a wall top.
  `0688` belongs into an inner corner. `0686` and `1186` have z = 0 at the waterline. `0697` winds round a post of 12 cm that is not included. `1197` lies on a rail 0.95 m high.
* **Wind** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The material recipe is in `UNREAL_IMPORT.md`.
* **Collision** only where a body would really be stopped: `1181`, `1184`, `1185` (foot or trunk), `1190` (stone), `1195` (thorns), `1197` (stem), `1199` (low heap). Everything else can be walked through.

## Where they belong
| Place | Young or thin | Full-grown or old |
|---|---|---|
| Paving, steps, walls | `0681` joint grass, `0685` wall fern, `0688` corner creeper, `0689` joint moss, `0690` lichen skin | `1188` flower cascade, `1196` ivy wall, `1197` wisteria on a rail, `1198` leaf drift |
| Shade, ravine, wood | `0684` heart plant, `0699` spruce twigs, `0700` seep | `1184` giant leaves, `1185` fern on a trunk, `1189` moss carpet, `1199` storm wood |
| Water edge | `0682` runner shoots, `0686` thin reeds | `1182` plume grass, `1186` closed reed bed, 2 m module |
| Dry slope, coast | `0683` curled grass, `0687` rosettes with runners, `0694` purple globes | `1181` tussock, `1183` ring grass, `1187` succulent carpet, `1190` lichen boulder, `1194` heather |
| Meadow, path edge | `0691` flat dock, `0692` red bells, `0693` daisies, `0695` thorn canes, `0698` coin leaves | `1191` dock thicket, `1192` red bush, `1193` cream umbels, `1195` thorn thicket, `1200` full meadow |

Good order for planting a slope: big pieces first (`1195`, `1184`, `1181`), then Batch_007, then the thin young pieces of this set at the outer edge so that no patch ends in a hard line.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0681_JointGrass_80cm | primary | 0.85 x 0.16 x 0.13 | one-off | 737 | 0 | middle of the joint at the paving surface, joint along X |
| ORRA-0682_RunnerShoots_SevenStems | primary | 1.33 x 0.66 x 0.64 | one-off | 984 | 0 | middle of the runner at the water or mud line |
| ORRA-0683_CurledHairGrass_ThreeTufts | primary | 0.47 x 0.42 x 0.19 | one-off | 2,331 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0684_HeartLeaf_FiveLeaves | primary | 0.62 x 0.49 x 0.4 | one-off | 1,760 | 0 | middle of the creeping root at ground level |
| ORRA-0685_WallFern_NineFronds | primary | 0.44 x 0.29 x 0.18 | one-off | 4,935 | 0 | the wall joint it grows from: wall face is y = 0 facing -Y (Unreal: +Y) |
| ORRA-0686_ReedShoots_OpenWater | primary | 1.38 x 0.86 x 1.77 | one-off | 961 | 0 | middle of the group at the waterline; stems go 0.3 m below it |
| ORRA-0687_PupRosettes_OnRunners | primary | 0.48 x 0.37 x 0.05 | one-off | 4,932 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0688_BellCreeper_InnerCorner | primary | 0.41 x 0.49 x 0.28 | one-off | 6,567 | 0 | inner corner: two walls stand at x = 0 and y = 0, the plant lies in the quarter +X +Y on z = 0 |
| ORRA-0689_JointMoss_TShape | primary | 1.04 x 0.79 x 0.04 | one-off | 3,333 | 0 | on the paving surface, long joint along X |
| ORRA-0690_LichenPlate_ForWalls | primary | 0.54 x 0.07 x 0.38 | one-off | 4,272 | 0 | on a wall face: y = 0 is the face, facing -Y (Unreal: +Y); origin = middle of the patch |
| ORRA-0691_DockSeedling_FlatRosette | primary | 0.32 x 0.33 x 0.14 | one-off | 768 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0692_RedBells_ThreeStems | primary | 0.41 x 0.31 x 0.42 | one-off | 1,417 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0693_CreamDaisies_FiveHeads | primary | 0.3 x 0.36 x 0.32 | one-off | 1,318 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0694_PurpleGlobes_SevenStems | primary | 0.36 x 0.41 x 0.42 | one-off | 2,481 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0695_ThornCanes_FourArches | primary | 1.95 x 1.57 x 0.61 | one-off | 4,308 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-0696_ClimbingIvy_OneRunner | primary | 1.15 x 0.08 x 2.14 | one-off | 4,978 | 0 | wall face is y = 0 facing -Y (Unreal: +Y); z = 0 is the ground at the wall foot |
| ORRA-0697_PostVine_TwoTurns | primary | 0.4 x 0.38 x 1.41 | one-off | 1,242 | 0 | axis of the post at ground level (post not included) |
| ORRA-0698_CoinLeaves_ThinScatter | primary | 1.58 x 1.12 x 0.02 | one-off | 1,740 | 0 | centre of the patch at ground level |
| ORRA-0699_SpruceTwigs_FiveCones | primary | 0.99 x 0.98 x 0.05 | one-off | 3,014 | 0 | centre of the patch at ground level |
| ORRA-0700_SeepPatch_RushesMoss | primary | 0.94 x 0.57 x 0.6 | one-off | 4,103 | 0 | centre of the patch at ground level; the moss rim dives 5 cm below it |
| ORRA-1181_TussockGrass_OldFoot | primary | 1.39 x 1.42 x 1.19 | one-off | 11,411 | 1 | centre of the plant at ground level (z = 0) |
| ORRA-1182_PlumeGrass_24Plumes | primary | 2.38 x 2.43 x 2.39 | one-off | 18,148 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1183_RingGrass_BareMiddle | primary | 1.55 x 1.48 x 0.7 | one-off | 7,596 | 0 | centre of the ring at ground level |
| ORRA-1184_GiantLeaves_NineLeaves | primary | 2.52 x 2.55 x 1.86 | one-off | 20,896 | 1 | centre of the plant at ground level (z = 0) |
| ORRA-1185_TrunkFern_17Fronds | primary | 2.17 x 2.1 x 1.84 | one-off | 23,241 | 1 | centre of the plant at ground level (z = 0) |
| ORRA-1186_ReedWall_2m | primary | 2.51 x 1.48 x 3 | 2 x 0 x 0 | 14,904 | 0 | start of the 2 m module at the waterline, middle of its depth; stems go 0.3 m below it |
| ORRA-1187_SucculentCarpet_RedStalks | primary | 1.19 x 0.84 x 0.41 | one-off | 23,000 | 0 | centre of the carpet at ground level; the rim dives 5 cm below it |
| ORRA-1188_FlowerCascade_WallTop | primary | 1.82 x 0.54 x 1.15 | one-off | 36,650 | 0 | front edge of the wall top: wall face is y = 0 facing -Y (Unreal: +Y), z = 0 = wall top, x = 0 the middle |
| ORRA-1189_MossCarpet_Hummocks | primary | 1.58 x 1.32 x 0.29 | one-off | 32,973 | 0 | centre of the carpet at ground level; the rim dives about 9 cm below it |
| ORRA-1190_LichenBoulder_Shell | primary | 1.43 x 1.17 x 0.77 | one-off | 23,381 | 1 | centre of the stone at ground level; the shell goes 0.2 m below it |
| ORRA-1191_DockThicket_NineStalks | primary | 1.76 x 1.59 x 1.53 | one-off | 22,692 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1192_RedFlowerBush_55Flowers | primary | 1.03 x 1.02 x 0.64 | one-off | 41,252 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1193_CreamUmbels_Tall | primary | 1.31 x 1.13 x 1.55 | one-off | 42,127 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1194_HeatherCushion_Woody | primary | 1.27 x 0.97 x 0.51 | one-off | 44,566 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1195_ThornThicket_2m6 | primary | 3.01 x 2.12 x 1.71 | one-off | 46,975 | 1 | middle of the thicket at ground level, long side along X |
| ORRA-1196_IvyWall_OldStems | primary | 2.37 x 0.24 x 2.84 | one-off | 86,332 | 0 | wall face is y = 0 facing -Y (Unreal: +Y); z = 0 is the ground at the wall foot, x = 0 the middle |
| ORRA-1197_Wisteria_Railing_2m | primary | 2.24 x 0.57 x 1.38 | 2 x 0 x 0 | 46,289 | 1 | start of the rail at ground level; rail axis is y = 0, z = 0.95 |
| ORRA-1198_LeafDrift_WallFoot | primary | 2.48 x 0.88 x 0.37 | one-off | 29,320 | 0 | wall face is y = 0 facing -Y (Unreal: +Y); z = 0 is the ground at the wall foot, x = 0 the middle |
| ORRA-1199_StormWood_Heap | primary | 1.91 x 1.8 x 0.55 | one-off | 16,154 | 1 | centre of the heap at ground level, long side along X |
| ORRA-1200_FullMeadow_3m | primary | 3.4 x 3.46 x 1.24 | one-off | 39,947 | 0 | centre of the patch at ground level |

### Notes per asset

* **ORRA-0681_JointGrass_80cm**: Low coastal grass that has only found the joint between two stones: a row 0.8 m long, 0.1 m wide, 6 to 15 cm high, with three seedlings. For paving joints, quay edges and step corners; turn it by 90 or 180 degrees to repeat it.
* **ORRA-0682_RunnerShoots_SevenStems**: Young river grass on its way into bare mud: seven shoots in a line on one creeping root, 0.6 m high at the old end and 0.25 m at the new one, 1.2 m long, with two cut stubs. Lay it with the small end towards the water in front of ORRA-0182 or 1182.
* **ORRA-0683_CurledHairGrass_ThreeTufts**: Three small tufts of dry, curled hair grass, 5 to 10 cm high, on hot stony ground where the tall dry grass has not established itself. 0.4 m wide in all. Good between the stones of ORRA-0630 and on wall tops in the sun.
* **ORRA-0684_HeartLeaf_FiveLeaves**: Young shade plant: five round heart-shaped leaves, 17 to 33 cm across, each on its own stalk from a creeping root, and one still rolled up. 0.36 m high, 0.6 m wide. The leaves are curved surfaces, not cards. Damp corners behind houses, foot of ORRA-0673.
* **ORRA-0685_WallFern_NineFronds**: Small fern rooted in a wall joint: nine feathered fronds up to 0.3 m hang out over the wall face, with a moss cushion and a few dead stalks. 0.45 m wide. Push the pivot into any mortar joint on the shady side; two or three at different heights are enough for a wall.
* **ORRA-0686_ReedShoots_OpenWater**: Eleven young reed stems standing apart in shallow water, 0.65 to 1.45 m high, no seed heads yet, one snapped over with its tip on the water. 1.4 m wide: you can see and walk between the stems. Use it as the thin outer edge of ORRA-0186 and 1186.
* **ORRA-0687_PupRosettes_OnRunners**: One fleshy rosette 13 cm across with eight daughter rosettes on red runners, 5 cm high, 0.45 m wide. Rosettes instead of the upright fingers of ORRA-0187. Rock ledges, roof edges, quay steps in the spray.
* **ORRA-0688_BellCreeper_InnerCorner**: Young creeper in the inner corner of a step or two walls: seven runners lie on the ground, six climb up to 0.26 m, 20 purple bell flowers, small heart-shaped leaves. 0.42 m along each side. For the other hand turn it by 90 degrees; do not mirror it with a negative scale.
* **ORRA-0689_JointMoss_TShape**: Moss that has only filled the joints: one strip 1.05 m long along X, two branches of 0.42 and 0.35 m for a paving with offset stones, 2 to 4 cm wide, up to 2 cm high. Lay it over the paving pieces and shift it until it sits on real joints.
* **ORRA-0690_LichenPlate_ForWalls**: Thin weathered skin for one upright stone, 0.54 x 0.36 m, standing 2 cm out of the wall, with 40 lichen patches in grey-green and ochre, from crumbs to 12 cm across. ORRA-0190 lies on the ground, this one goes on walls, gate piers and quay faces; the rim dives 5 cm into the wall.
* **ORRA-0691_DockSeedling_FlatRosette**: First-year dock: nine wavy leaves with red veins pressed almost flat to the ground, three withered ones underneath and a tuft of young ones in the middle, no seed stalk. 0.33 m wide, 12 cm high. Trodden paths, yard edges, between ORRA-0191 and 1191.
* **ORRA-0692_RedBells_ThreeStems**: Three arching stems with fifteen hanging red bells above a small rosette of narrow leaves, 0.37 m high, 0.4 m wide. Hanging bells instead of the open flowers of ORRA-0192. Place singly on banks and beside steps.
* **ORRA-0693_CreamDaisies_FiveHeads**: Five cream daisies, one closed and one bud, faces turned to the fixed sun (+X), over a flat rosette of lobed leaves; 0.3 m high. Ray flowers instead of the flat heads of ORRA-0193. Scatter over short grass.
* **ORRA-0694_PurpleGlobes_SevenStems**: Seven round purple flower heads on bare stems over a tuft of round leaves, 0.42 m high. Globes instead of the spikes of ORRA-0194. For thin soil on slopes and cliff edges.
* **ORRA-0695_ThornCanes_FourArches**: Four arching thorn canes with three-part leaves and a few dark and red berries, 0.65 m high, 1.95 m across; two canes touch the ground again. You can step through it, so it has no collision. Fringe of ORRA-0195 and 1195, broken walls, path edges.
* **ORRA-0696_ClimbingIvy_OneRunner**: Young ivy that climbs: one stem rooted at the wall foot grows 2.05 m up with nine side shoots to alternate sides, held by short clinging roots; 1.15 m wide. ORRA-0196 hangs down from the wall top, this one starts at the ground.
* **ORRA-0697_PostVine_TwoTurns**: Young vine that winds two and a half times round a post, pipe or lamp column of 12 cm thickness, 1.3 m high, with six coiled tendrils and a free tip. For other thicknesses scale X and Y only, between 0.8 and 1.3. The post itself is not included.
* **ORRA-0698_CoinLeaves_ThinScatter**: Ninety-five small round leaves and nine catkins of the pale trees (ORRA-0173, 0179, 0679), thinly spread over 1.55 x 1.1 m with bare ground between. Small coins instead of the large brown leaves of ORRA-0198. Paving under street trees, puddle edges, steps.
* **ORRA-0699_SpruceTwigs_FiveCones**: What the wind breaks off a spruce: nine green twigs 12 to 30 cm long, five closed cones and loose brown needles over a metre of ground. Bare sticks are in ORRA-0199, storm wood in 1199. Under ORRA-0165, 0665, 1165.
* **ORRA-0700_SeepPatch_RushesMoss**: Young wet patch where water seeps out of a bank: a moss cushion 0.85 x 0.6 m with three clumps of rush, five small cream flowers and three seedlings. 0.55 m high. Below outfalls, at the foot of slopes, beside ORRA-0246.
* **ORRA-1181_TussockGrass_OldFoot**: Old tussock of the coast grass: a raised foot of matted dead blades 0.45 m high and 0.45 m thick, a brown skirt around it, a green crown on top, 22 seed stalks; 1.1 m high, 1.4 m wide. The foot blocks the player, the blades do not. Set five to fifteen with 0.8 to 2 m between them on wet headland; short grass is ORRA-0181.
* **ORRA-1182_PlumeGrass_24Plumes**: Full-grown river grass in flower: 24 cream plumes up to 2.4 m above a dense fountain of long blades, 2.4 m wide at the tips. Hides a standing person. River banks, back of ponds, ends of walls; the plain clump is ORRA-0182.
* **ORRA-1183_RingGrass_BareMiddle**: Dry grass that has grown outwards for decades: a ring 0.9 m across at the foot and 1.5 m at the tips, bare in the middle with dead straw and moss, open on one side, about 30 seed heads, 0.65 m high. Hot stony slopes. The single tuft is ORRA-0183.
* **ORRA-1184_GiantLeaves_NineLeaves**: Giant shade plant: nine lobed leaves 0.6 to 1.2 m across on bristly red stalks, two upright flower cones at the foot, 1.75 m high, 2.5 m wide. The leaves are curved surfaces with raised ribs underneath, so one can stand below them. Ravines, stream edges, damp courtyards; one or two in a place. Only the foot blocks.
* **ORRA-1185_TrunkFern_17Fronds**: Very old fern on its own trunk: 0.75 m of root felt and stubs of old fronds, 17 fronds up to 1.4 m long, a collar of dead brown ones, five rolled young ones. 1.6 m high, 2.2 m wide. Shaded gullies and under ORRA-1173; young ferns are ORRA-0185 and 0685.
* **ORRA-1186_ReedWall_2m**: Closed reed bed, 2 m along X, 0.75 m deep at the foot and 1.5 m at the leaf tips, 1.8 to 2.7 m high, 104 stems, 42 with feathery brown heads, broken straw at the foot. A sight screen along water. Modules stand side by side without a matching edge; let them overlap by 0.1 m, turn every second one by 180 degrees. Single clumps are ORRA-0186, the thin edge is 0686.
* **ORRA-1187_SucculentCarpet_RedStalks**: Closed cushion of 64 fleshy rosettes, 1.2 x 0.85 m, 9 cm high, with seven red-stemmed flower stalks up to 0.35 m. Rock ledges, harbour walls, old roofs near the sea. Single plants for the edge: ORRA-0687.
* **ORRA-1188_FlowerCascade_WallTop**: Old flowering creeper that has filled a wall top and falls over its edge: 1.8 m wide, lies 0.35 m deep on the wall, hangs down up to 1 m, 230 purple and cream flowers. Garden walls, terrace edges, quay walls above the splash. The flat mat is ORRA-0188.
* **ORRA-1189_MossCarpet_Hummocks**: One closed, hummocky moss surface 1.6 x 1.3 m, up to 20 cm high, with feather moss, patches of spore stalks, three little ferns and seven small caps. It is a single skin, so it can be laid over roots, stones and steps; keep it within 25 degrees of level. Separate cushions are ORRA-0189, joints 0689.
* **ORRA-1190_LichenBoulder_Shell**: Shell for a whole boulder, 1.45 x 1.2 m, 0.55 m high, grown over with 110 lichen patches up to 0.3 m across (more ochre on the sunny +X side) and grey tufts. Put it over a plain rock of the kit or use it as a boulder of its own; it is open underneath. The flat cap is ORRA-0190, the wall plate 0690.
* **ORRA-1191_DockThicket_NineStalks**: Five old dock plants grown into one stand: 55 wavy leaves up to 0.55 m long, nine branched seed stalks up to 1.45 m, rust-brown; 1.7 m wide. Back of yards, abandoned plots, dung heaps. The single plant is ORRA-0191, the flat seedling 0691.
* **ORRA-1192_RedFlowerBush_55Flowers**: Full-grown red wildflower: a round bush 1.1 m wide and 0.62 m high with 55 open flowers turned a little to the fixed sun (+X) and seven buds. Beds, foot of walls, road banks. Loose groups: ORRA-0192; hanging bells: 0692.
* **ORRA-1193_CreamUmbels_Tall**: Tall stand of cream meadow umbels: nine branched stems up to 1.5 m, 27 double flower heads 11 to 24 cm wide, feathered leaves, long grass at the foot; 1.2 m wide. Meadow edges, river paths, behind fences. The low tuft is ORRA-0193.
* **ORRA-1194_HeatherCushion_Woody**: Woody dwarf shrub of the hillside in full flower: gnarled stems spread from one root, about 520 upright purple flower twigs in one closed cushion, 1.3 x 1.0 m, 0.45 m high. Set in groups with bare stone between. The young spikes are ORRA-0194, the round heads 0694.
* **ORRA-1195_ThornThicket_2m6**: Impenetrable thorn thicket, 3 m along X, 2.1 m deep at the tips and 1 m in the dense middle, 1.5 m high: thirty arching canes, some as thick as a wrist, large thorns, 58 red hips. The collision box blocks the player; use it to close a path without an invisible wall. The single bush is ORRA-0195, loose canes 0695.
* **ORRA-1196_IvyWall_OldStems**: Old ivy that covers a wall from the ground: four stems up to 10 cm thick, a leaf skin 5 to 14 cm deep, 2.4 m wide at 1.5 m height and 2.7 m high, bare at the foot, ragged edges and a few gaps, 13 loose shoots. Put two or three side by side with 0.4 m overlap; mirror by turning is not possible, so vary with ORRA-0696 (single runner) and 0196 (hanging).
* **ORRA-1197_Wisteria_Railing_2m**: Old wisteria on a railing or low wall: twisted trunks rise in the middle behind the rail, three woody stems run along it, 19 hanging purple flower clusters up to 0.46 m, feathered leaves. 2 m module: the stems meet at both ends, so ORRA-0197 can follow. For a rail up to 7 cm thick at 0.95 m; the rail is not included. To continue without a second trunk use 0197.
* **ORRA-1198_LeafDrift_WallFoot**: Leaves blown together against a wall: a heap 2.1 m long, 0.6 m deep and up to 0.3 m high, with stray leaves around it to 2.5 x 0.9 m, about 1700 curled leaves over a closed core, with twigs. The back is flat and stands against the wall. Dead ends of lanes, behind steps, between buttresses. Flat patches: ORRA-0198, thin small leaves 0698.
* **ORRA-1199_StormWood_Heap**: Storm wood: 17 broken branches up to 1.9 m long and 8 cm thick, tangled in a heap about 1.9 x 1.8 m and 0.5 m high, torn ends, dead leaves underneath. The low box can be stepped over. Under ORRA-0162 and 1162, on slipways, against bridge piers. Small twigs: ORRA-0199.
* **ORRA-1200_FullMeadow_3m**: Wet meadow at its fullest: a closed round patch 3 m across (3.4 m at the leaf tips), knee to hip high (up to 1.25 m): 58 grass tufts, docks, rushes, cream umbels, 48 red and 42 purple flowers. Lower towards the edge, so patches overlap well by a third. No ground included. The 2 m patch is ORRA-0200, the young wet spot 0700.

## Materials

| Slot | Tile (m) | Map size |
|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |
| M_BM_BarkPale | 1.0 | 1024 px |
| M_BM_FoliageAtlas | 1.0 | 2048 px |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |
| M_BM_Moss | 1.0 | 1024 px |
| M_BM_TimberWeathered | 2.0 | 2048 px |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 28 passed clean, 12 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0683_CurledHairGrass_ThreeTufts: normals: 0 zero-length/non-finite, 8.74% of corners oppose their face
* ORRA-0688_BellCreeper_InnerCorner: uv_area: 40 of 6567 triangles (0.61%) have no UV area
* ORRA-0690_LichenPlate_ForWalls: texel_density: M_BM_LimestoneWeathered: 3.91x the density its 2.0 m tile implies
* ORRA-0692_RedBells_ThreeStems: uv_area: 30 of 1417 triangles (2.12%) have no UV area
* ORRA-0693_CreamDaisies_FiveHeads: uv_area: 12 of 1318 triangles (0.91%) have no UV area
* ORRA-0694_PurpleGlobes_SevenStems: uv_area: 14 of 2481 triangles (0.56%) have no UV area
* ORRA-0695_ThornCanes_FourArches: uv_area: 144 of 4308 triangles (3.34%) have no UV area
* ORRA-0700_SeepPatch_RushesMoss: texel_density: M_BM_Moss: 2.38x the density its 1.0 m tile implies
* ORRA-1183_RingGrass_BareMiddle: normals: 0 zero-length/non-finite, 2.13% of corners oppose their face
* ORRA-1187_SucculentCarpet_RedStalks: texel_density: M_BM_Moss: 2.18x the density its 1.0 m tile implies
* ORRA-1188_FlowerCascade_WallTop: uv_area: 460 of 36650 triangles (1.26%) have no UV area
* ORRA-1195_ThornThicket_2m6: normals: 0 zero-length/non-finite, 1.04% of corners oppose their face

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water,
walls, rails and paving are stand-ins, and some of the plants between them are from Batch_007.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest (`validation/`).
* **Faces:** stems, stones and cushions were checked for surfaces that are turned inside out. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.

## Decisions for the project
* **Wisteria and thorn hips** (`1197`, `1195`) are recognisable earth plants because the concept pictures show climbers of that kind. If Orra's plants should look stranger, the atlas cells can change without touching a mesh.
* **`1200`** is made for a wet year. For a dry season use the grass sets of Batch_007 alone.

## Known weak points
* **No plant has been seen in Unreal.** Loose leaves under Nanite are the largest cost risk: test ten of `1200` side by side before filling a map.
* **Flowers are simple.** Petals are single sheets with few corners; they hold from about half a metre, not for a macro shot.
* **Lichen on `0690` and `1190`** is a thin raised shell. It fits its own stone only; no lichen texture for other stones exists yet.
* **`0690`** is a stone of its own that sticks 2 cm out of the wall. It looks right in rubble walls and wrong in smooth ashlar.
* **The barks have no height map.** Close-ups rely on the normal map.
* **`0689` and `0681`** do not know your paving. They must be shifted by hand until they sit on real joints.
