# Batch_012 - Homes, textiles, workshop and trades

Forty families in two groups: rows 0301 to 0320 furnish a house, rows 0321 to 0340 fill the workshops of a carpenter, a potter, a sailmaker, a tailor, a weaver
and a tanner. Two companion meshes come with them: the mattresses of the two beds.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). Pivot = centre at floor level. Wall pieces (0315, 0318, 0319, 0323, 0332, 0340) and the curtain rail 0314 lie with their back on the plane y = 0; the
  manifest says where along the height the pivot sits.
* **The mattresses are separate.** Put each on the `mattress` point of its bed. A bed without one shows its slats.
* **Books, spools and cloth share one dye atlas** (`M_BM_DyedClothAtlas`): eight muted dyes, bookcloth in the upper half, wound thread in the lower half. Do not tile or tint it as a whole.
* **The rug 0316 and the picture 0318 use one image each**, not a tile. The rug pattern, the blanket patterns and the painted coast were made for this set; they copy nothing.
* Tools in 0321, 0322, 0323, 0330, 0336 and 0337 are fixed parts of their furniture. They come from one family of tool shapes, so they look alike on purpose.
* The hood 0340 is brown, heat-stained copper (`M_BM_CopperBrowned`). Kitchen copper stays bright, outdoor copper stays green.

## What goes together

| Use | Pieces |
|---|---|
| Bedroom | 0301 or 0302 with mattress, 0304, 0305, 0306, 0307, 0308, 0316, 0320 |
| Living room | 0309, 0310, 0311, 0312, 0313, 0314, 0317, 0318, 0319 |
| Room divider | 0313, 0315 |
| Carpenter | 0321, 0322, 0323, 0324, 0325, 0326, 0337, 0338, 0339 |
| Potter | 0327, 0328, 0329 |
| Sailmaker and tailor | 0330, 0331, 0332, 0333, 0335, 0339 |
| Weaver, tanner, smith | 0334, 0336, 0340 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0301_SingleBedFrame | primary | 2.02 x 0.94 x 1.06 | one-off | 8,180 | 3 | centre at floor level; the head end is on -X |
| ORRA-0302_DoubleBedFrame | primary | 2.15 x 1.54 x 1.25 | one-off | 9,134 | 3 | centre at floor level; the head end is on -X |
| ORRA-0303_RolledSleepingMat | primary | 0.79 x 0.26 x 0.31 | one-off | 14,604 | 1 | centre of the resting line; the roll lies along X |
| ORRA-0304_LayeredBlanket | primary | 0.57 x 0.44 x 0.15 | one-off | 6,952 | 1 | centre of the underside; the folded edge faces -Y (Unreal: +Y) |
| ORRA-0305_Pillow | primary | 0.62 x 0.49 x 0.14 | one-off | 5,140 | 1 | centre of the underside |
| ORRA-0306_Wardrobe | primary | 1.35 x 0.64 x 2.02 | one-off | 10,360 | 1 | centre at floor level; the doors are on -Y (Unreal: +Y) |
| ORRA-0307_DrawerChest | primary | 1.01 x 0.53 x 0.92 | one-off | 8,628 | 1 | centre at floor level; the drawers are on -Y (Unreal: +Y) |
| ORRA-0308_SideTable | primary | 0.47 x 0.48 x 0.57 | one-off | 3,276 | 3 | centre of the base at ground level |
| ORRA-0309_WovenStool | primary | 0.38 x 0.38 x 0.42 | one-off | 7,464 | 1 | centre of the base at ground level |
| ORRA-0310_DiningChair | primary | 0.45 x 0.53 x 0.95 | one-off | 3,968 | 2 | centre of the seat at floor level; it faces -Y (Unreal: +Y) |
| ORRA-0311_BenchCushion | primary | 1.2 x 0.49 x 0.09 | one-off | 12,180 | 1 | centre of the underside; the ties are on +Y |
| ORRA-0312_Bookshelf | primary | 1.02 x 0.35 x 1.88 | one-off | 15,836 | 1 | centre at floor level; the books face -Y (Unreal: +Y) |
| ORRA-0313_FoldingScreen | primary | 1.59 x 0.25 x 1.62 | one-off | 9,708 | 3 | centre of the floor line; the middle panel stands diagonally |
| ORRA-0314_CurtainRail | primary | 1.97 x 0.16 x 2.21 | one-off | 25,856 | 0 | wall plane at floor level under the middle of the rail (the rail is at z = 2.18) |
| ORRA-0315_DoorHanging | primary | 1.29 x 0.09 x 1.97 | one-off | 8,224 | 0 | wall plane at floor level, middle of the doorway (the pole is at z = 2.12) |
| ORRA-0316_HandwovenRug | primary | 2.19 x 1.37 x 0.03 | one-off | 11,164 | 0 | centre on the floor |
| ORRA-0317_CeramicVase | primary | 0.46 x 0.36 x 0.89 | one-off | 6,928 | 1 | centre of the base at ground level |
| ORRA-0318_FramedCoastPicture | primary | 0.72 x 0.03 x 0.68 | one-off | 720 | 0 | wall plane at the centre of the picture, which faces -Y (Unreal: +Y); hang it at 1.5 m |
| ORRA-0319_CoatHooks | primary | 0.96 x 0.17 x 0.88 | one-off | 6,852 | 1 | wall plane at the middle of the board; mount it at 1.7 m |
| ORRA-0320_LaundryHamper | primary | 0.5 x 0.5 x 0.72 | one-off | 38,296 | 1 | centre of the base at ground level |
| ORRA-0301_SingleBed_Mattress | companion | 1.9 x 0.84 x 0.17 | one-off | 9,876 | 1 | centre of the underside |
| ORRA-0302_DoubleBed_Mattress | companion | 1.94 x 1.38 x 0.19 | one-off | 9,876 | 1 | centre of the underside |
| ORRA-0321_CarpenterWorkbench | primary | 2.13 x 0.95 x 1.01 | one-off | 17,912 | 7 | centre at floor level; the leg vise is on -Y (Unreal: +Y) |
| ORRA-0322_ToolCabinet | primary | 1.3 x 0.86 x 1.79 | one-off | 20,320 | 7 | centre at floor level; it opens towards -Y (Unreal: +Y) |
| ORRA-0323_ToolPegboard | primary | 1.5 x 0.13 x 0.92 | one-off | 22,308 | 1 | wall plane at the centre of the board, which faces -Y (Unreal: +Y); mount it at 1.5 m |
| ORRA-0324_Sawbuck | primary | 1.99 x 1.15 x 1.22 | one-off | 5,949 | 3 | centre at ground level; the log lies along X |
| ORRA-0325_PlankStack | primary | 3.11 x 1.18 x 0.54 | one-off | 11,752 | 5 | centre at ground level; planks run along X |
| ORRA-0326_OffcutBundle | primary | 1.35 x 0.48 x 0.28 | one-off | 6,312 | 2 | centre at ground level; the pieces lie along X |
| ORRA-0327_CeramicKiln | primary | 2.72 x 2.59 x 3.06 | one-off | 28,704 | 7 | centre at ground level; the bricked-up door faces -Y (Unreal: +Y) |
| ORRA-0328_PottersWheel | primary | 1.12 x 1.15 x 1.03 | one-off | 12,336 | 8 | centre of the wheel at floor level; the seat is on -Y (Unreal: +Y) |
| ORRA-0329_PotteryDryingRack | primary | 1.59 x 0.46 x 1.8 | one-off | 36,500 | 8 | centre at floor level |
| ORRA-0330_SailCuttingTable | primary | 2.6 x 1.19 x 0.99 | one-off | 20,652 | 5 | centre at floor level |
| ORRA-0331_SailclothRoll | primary | 2.38 x 0.4 x 0.33 | one-off | 26,376 | 1 | centre at ground level; the roll lies along X |
| ORRA-0332_SailRepairPanel | primary | 2.04 x 0.32 x 2.23 | one-off | 25,524 | 0 | wall plane at floor level, in the middle (the spar is at z = 2.27) |
| ORRA-0333_TailorsForm | primary | 0.48 x 0.42 x 1.72 | one-off | 14,136 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0334_FloorLoom | primary | 1.28 x 1.1 x 1.56 | one-off | 18,320 | 2 | centre at floor level; the weaver sits on -Y (Unreal: +Y) |
| ORRA-0335_ThreadSpools | primary | 0.46 x 0.42 x 0.24 | one-off | 22,372 | 1 | centre of the tray, standing surface |
| ORRA-0336_TannerWorktable | primary | 1.86 x 0.92 x 1.05 | one-off | 26,808 | 4 | centre at floor level |
| ORRA-0337_ClampBench | primary | 1.4 x 0.77 x 1.11 | one-off | 12,518 | 8 | centre at floor level; the vise is on -Y (Unreal: +Y) |
| ORRA-0338_SmallPartsCabinet | primary | 1 x 0.41 x 1.18 | one-off | 22,848 | 2 | centre at floor level; the drawers are on -Y (Unreal: +Y) |
| ORRA-0339_TaskLamp | primary | 0.59 x 0.21 x 0.65 | one-off | 5,596 | 4 | centre of the foot, standing surface; the light falls towards +X |
| ORRA-0340_VentHood | primary | 1.52 x 0.85 x 1.63 | one-off | 11,342 | 5 | wall plane at the lower edge of the hood, in the middle; mount it at 1.9 to 2.0 m |

### Notes per asset

* **ORRA-0301_SingleBedFrame**: Turned bed frame for a 90 x 190 cm mattress with 13 slats. The straw mattress is a separate mesh; put it on `mattress`.
* **ORRA-0302_DoubleBedFrame**: Painted and panelled bed frame for a 140 x 195 cm mattress, headboard 1.23 m high. The mattress is a separate mesh; put it on `mattress`.
* **ORRA-0303_RolledSleepingMat**: Straw mat, 78 cm wide, rolled and strapped with a carrying loop, 22 cm thick. The spiral is real geometry at both ends.
* **ORRA-0304_LayeredBlanket**: Two folded blankets, a thick woven one with a diamond pattern below and a striped one on top, 56 x 42 x 15 cm. Every layer of the fold is modelled.
* **ORRA-0305_Pillow**: Feather pillow with creased corners and two tie ribbons, 62 x 42 x 13 cm.
* **ORRA-0306_Wardrobe**: Panelled wardrobe with arched door panels, two drawers and a moulded top, 1.24 x 0.58 m, 2.02 m high. Doors and drawers are closed and fixed; a key sits in the lock.
* **ORRA-0307_DrawerChest**: Painted chest with three wide and two small drawers, glazed knobs, 1.0 x 0.53 m, 0.92 m high. Drawers are closed and fixed.
* **ORRA-0308_SideTable**: Round table on a turned column with three curved feet, 47 cm across, 58 cm high. Fits beside the beds or a chair.
* **ORRA-0309_WovenStool**: Turned stool with a wound rush seat, 38 x 38 cm, seat height 42 cm.
* **ORRA-0310_DiningChair**: Kitchen chair with curved back legs, seat height 45.5 cm, 94 cm high. Goes with ORRA-0299.
* **ORRA-0311_BenchCushion**: Buttoned bench cushion of blanket cloth with leather piping and ties, 118 x 40 x 7.5 cm. Fits the benches of Batch_009.
* **ORRA-0312_Bookshelf**: Open bookcase, 0.98 x 0.30 m, 1.88 m high, with about 100 single books in eight dyes, a leaning one, a flat stack, rolled charts, a small jar and a box. Book backs carry plain bands, no lettering.
* **ORRA-0313_FoldingScreen**: Three-panel folding screen, 1.6 m wide as it stands, 1.62 m high: slatted below, cloth above, one panel in clay red. The panels are one mesh in this position.
* **ORRA-0314_CurtainRail**: Iron rail 1.8 m long at 2.18 m with two linen curtains on 19 rings, one drawn, one tied back. The cloth is modelled in its folds and does not move; no collision.
* **ORRA-0315_DoorHanging**: Heavy woven door cloth on a wooden pole, 1.08 m wide, for door openings of 0.95 to 1.0 m. Leather loops, weighted hem and fringe; it ends 19 cm above the floor. No collision, so characters walk through it.
* **ORRA-0316_HandwovenRug**: Handwoven rug, 2.0 x 1.35 m plus fringe, about 1 cm thick, with one wrinkle and a lifted corner. The pattern of tide lines and lozenges is our own and fills one texture; do not tile it. No collision.
* **ORRA-0317_CeramicVase**: Everyday glazed vase with two lugs, 34 cm high, with nine dried grasses and seed heads; 85 cm high in all.
* **ORRA-0318_FramedCoastPicture**: Painted view of a coast with a small town and a low amber sun, 60 x 45 cm in a moulded 6 cm frame, on a nail and cord. The picture is generated for this set; swap the texture for other pictures. No collision.
* **ORRA-0319_CoatHooks**: Peg board with a hat shelf, 0.92 m wide, five turned pegs, a woven scarf and a straw hat hanging on it.
* **ORRA-0320_LaundryHamper**: Lidded willow basket for washing, 0.46 m across, 0.68 m high, with a striped towel caught under the lid. Every rod is modelled.
* **ORRA-0301_SingleBed_Mattress**: Ticking mattress, 190 x 84 x 15 cm, stuffed with straw and tied through in 18 places. For ORRA-0301.
* **ORRA-0302_DoubleBed_Mattress**: Canvas mattress, 194 x 138 x 17 cm, tied through in 18 places. For ORRA-0302.
* **ORRA-0321_CarpenterWorkbench**: Joiner's bench 1.92 x 0.66 m, top at 0.86 m, with leg vise, end vise, bench dogs, tool well, a board held for planing, plane, mallet, chisels, brace, square and file. Tools and shavings are part of the mesh.
* **ORRA-0322_ToolCabinet**: Painted tool cabinet with both doors open: saws and hammers on the back, chisels and files on one door, square, pliers and shears on the other, planes on the deck, six drawers, one of them pulled out. 1.0 x 0.4 m, 1.79 m high; it needs 0.5 m of room in front for the doors.
* **ORRA-0323_ToolPegboard**: Tool board 1.50 x 0.92 m: two saws, three hammers, mallet, brace, square, nine chisels, five files, shears, pliers, tongs, a coil of cord and a small shelf. Every tool rests on pegs or in a rack.
* **ORRA-0324_Sawbuck**: Sawbuck with two bolted crosses, a log of 23 cm in it, a bow saw standing in its cut, three sawn billets and sawdust below. Bark is the oak bark of Batch_007.
* **ORRA-0325_PlankStack**: 33 planed planks of 3.0 m x 20 x 4 cm on bearers, with spacer battens between the layers so air passes through, tied twice. Every plank is modelled.
* **ORRA-0326_OffcutBundle**: 19 weathered offcuts of different sizes, some with old nails, tied up with two ropes. 1.2 m long, 0.46 m wide, 0.3 m high.
* **ORRA-0327_CeramicKiln**: Round updraught kiln for pottery, 2.7 m across with its three fire mouths, 2.95 m high. The door is walled up for firing, with two plugged spy holes; iron hoops, damper plate on the flue. Closed exterior, no inside.
* **ORRA-0328_PottersWheel**: Kick wheel with a banded flywheel, splash tray, seat and foot bar, 1.12 m wide, a jar being thrown, water bowl, clay and tools. The wheel does not turn; ask for a split version if it should.
* **ORRA-0329_PotteryDryingRack**: Slatted rack 1.6 x 0.46 m, 1.78 m high, with 50 unfired pots: crocks, jugs, bowls, bottles, plates and cups. All forms are our own and also used for the glazed pieces of the kitchen set.
* **ORRA-0330_SailCuttingTable**: Low table for cutting sails, 2.6 x 1.16 m, 0.76 m high: a roll of canvas on stands, two cut panels, one hanging over the edge, shears, measuring rule, two weights, twine, wax and a leather palm.
* **ORRA-0331_SailclothRoll**: Sailcloth rolled on a pole, 2.2 m long, 0.34 m thick, tied in three places. The spiral is real; the free edge shows bolt rope and nine brass eyelets.
* **ORRA-0332_SailRepairPanel**: Sail hung on a wall spar for repair, 1.72 x 1.8 m: laced head, seams, one patch sewn on, a second one half finished with the needle still hanging, reef lines and corner rings. No collision.
* **ORRA-0333_TailorsForm**: Dressmaker's form of padded linen on a turned stand with three feet, 1.73 m high, wooden arm and neck caps, seam lines and a tape measure round the neck.
* **ORRA-0334_FloorLoom**: Two-shaft floor loom, 1.28 x 1.1 m, 1.56 m high, with blanket cloth on it: 60 warp threads in an open shed, heddles, swinging reed, two treadles, ratchets and a shuttle. The cloth matches the blankets ORRA-0304.
* **ORRA-0335_ThreadSpools**: Thread stand 46 x 22 cm with nine full spools and one empty, in eight dyes, plus a coil of yarn and two loose spools.
* **ORRA-0336_TannerWorktable**: Heavy plank table for working hides, 1.86 x 0.84 m: one hide hanging over the front, two-handled knife, scraper, brush, bucket, salt crock and three rolled hides below.
* **ORRA-0337_ClampBench**: Repair bench 1.4 x 0.62 m, top at 0.88 m: iron vise with a part in it, three glued boards under two bar clamps, three screw clamps and an anvil block on the shelf, hammer, pliers, file.
* **ORRA-0338_SmallPartsCabinet**: Cabinet with 48 small drawers, brass cup pulls and blank label frames, 1.0 x 0.33 m, 1.12 m high. Two drawers stand open with nails and pins in them; a dish of bolts and a tray of rod ends on top.
* **ORRA-0339_TaskLamp**: Bench lamp with two hinged brass arms, a counterweight and a copper shade, 0.66 m high. The bulb is emissive; put a spot light of about 60 degrees at (0.21, 0, 0.47) m, pointing along the shade. The pose is fixed.
* **ORRA-0340_VentHood**: Copper extraction hood over a forge or stove, 1.50 x 0.84 m, on two stays, with a 30 cm flue 1.62 m up and a damper with lever. Open below, the inside is modelled. The pipe ends open: lead it into a wall, roof or the next pipe.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedCoast | 0.6 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RugTideLines | 1.65 | 2048 px |  |
| M_BM_RushCord | 0.25 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WetClay | 0.5 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 29 passed clean, 13 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0314_CurtainRail: pivot: origin is 0.020 m outside the bounds
* ORRA-0314_CurtainRail: texel_density: M_BM_RopeFibre: 2.35x the density its 0.125 m tile implies
* ORRA-0315_DoorHanging: pivot: origin is 0.183 m outside the bounds
* ORRA-0323_ToolPegboard: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 2.37x the density its 1.0 m tile implies
* ORRA-0324_Sawbuck: texel_density: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies
* ORRA-0325_PlankStack: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-0326_OffcutBundle: texel_density: M_BM_RopeFibre: 2.61x the density its 0.125 m tile implies
* ORRA-0330_SailCuttingTable: texel_density: M_BM_RopeFibre: 6.16x the density its 0.125 m tile implies
* ORRA-0331_SailclothRoll: texel_density: M_BM_RopeFibre: 2.62x the density its 0.125 m tile implies
* ORRA-0332_SailRepairPanel: pivot: origin is 0.131 m outside the bounds
* ORRA-0332_SailRepairPanel: texel_density: M_BM_RopeFibre: 2.45x the density its 0.125 m tile implies
* ORRA-0334_FloorLoom: texel_density: M_BM_RopeFibre: 4.07x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 3.86x the density its 1.0 m tile implies
* ORRA-0335_ThreadSpools: texel_density: M_BM_DyedClothAtlas: 2.85x the density its 1.0 m tile implies
* ORRA-0336_TannerWorktable: texel_density: M_BM_RopeFibre: 4.57x the density its 0.125 m tile implies
* ORRA-0337_ClampBench: texel_density: M_BM_RopeFibre: 3.22x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision and materials are untested there.
* Cloth is still: curtains, hangings and the repair sail do not move. They are thin closed shells, so they show from both sides without a two-sided material.
* Doors and drawers are fixed. 0322 and 0338 have some modelled open; 0306 and 0307 are closed and empty of detail inside.
* The kiln 0327, the loom 0334 and the wheel 0328 are standing models. No part turns on its own.
* `ORRA-0329` has 36,500 triangles because every pot is modelled. `ORRA-0320` has 38,300 because the wicker is woven rods, not a picture. Fine with Nanite, heavy without it.
* Thin cords use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended: a 5 mm cord has thinner strands than a mooring line.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0306_Wardrobe`, `0307_DrawerChest` and `0338_SmallPartsCabinet`: a thin loose tongue inside the boards closes the open joints of 4 mm, so no light comes through. `0307` and `0312_Bookshelf`: sides and back now reach the underside of the top; `0307` also has a bottom board. Origin, size, connection points, collision and material names are unchanged.
* `0310_DiningChair`: in the two bent rails of the back, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the rings of `0314_CurtainRail` hang on the rail; the sewn squares of `0315_DoorHanging`, the two pots of `0328_PottersWheel`, the canvas of `0330_SailCuttingTable` and the pedals of `0334_FloorLoom` (9 to 27 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0330_SailCuttingTable` 10 mm lower, `0334_FloorLoom` 31 mm shorter.
