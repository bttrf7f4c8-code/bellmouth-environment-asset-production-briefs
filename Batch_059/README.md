# Batch_059 - Workshops and trades: at work, worn down, and repaired

Catalog rows **ORRA-1821 to 1840** (variant V4, in-use layout with safe working clearances), **ORRA-2321 to 2340** (V5, heavy use, scuffed) and **ORRA-2821 to 2840** (V6, maintained older repaired
arrangement): 60 assets, 60 meshes. They continue the workshop set `ORRA-0321` to `0340` (Batch_012) and its compact and larger versions (Batch_036).

None is a recoloured copy of an earlier piece. Every row was built again for its group:
* **V4, somebody is working here:** a board half planed, a log in the saw cut, a coat pinned on the form. Each piece says in its notes how much room the worker needs, and the point `work place` marks where they stand.
* **V5, used hard for years:** hollows, saw cuts, dents, tears, glaze runs and dried clay. The larger marks are modelled, not painted on.
* **V6, old and kept going:** new feet, keys, straps, patches, splints and drawers from somewhere else. Every repair answers a break that can be seen.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the floor, z = 0, in the middle. The working side looks to -Y in Blender (Unreal: +Y). Pieces that belong against a wall (`1838`, `2322`, `2334`, `2338`) have it in the middle of the back edge.
* **Kilns:** `1827` climbs towards +X, `2327` has the pivot in its axis, `2827` in the middle of the front.
* **Hanging pieces:**

| Piece | Where the pivot goes |
|---|---|
| `1823`, `2323`, `2823` tool walls | wall, lower edge, 0.95 m above the floor |
| `2822` tool cabinet | wall, lower edge, 0.95 to 1.05 m |
| `2835` spool board | wall, lower edge, about 1.2 m |
| `2838` drawer cabinet with jars | wall, about 0.9 m |
| `1839` rail lamp | wall, middle of the rail, 0.55 m above the bench top |
| `2839` clamp lamp | bench top, 5 cm behind the front edge |
| `2339` hand lamp | ceiling, point of the hook |
| `2332`, `2832` sail panels | middle of the beam or yard, about 2.3 m above the floor |
| `2340` hood on chains | middle of the lower edge, 2.05 m |
| `2840` wall hood | wall, lower edge, 1.9 m or more |

* **Small pieces** (`1835`, `2335`): centre of the underside, for a table.

## Sizes
| Row | At work (V4) | Worn (V5) | Repaired (V6) |
|---|---|---|---|
| 21 Workbench | board being planed, 2.30 x 0.68 m | two slabs on log legs, 1.96 x 0.66 m | keyed crack, new vise jaw, 2.04 m |
| 22 Tool cabinet | trolley, 0.78 x 0.48 m | sheet-iron locker, 1.86 m high | on the wall, new back and one new door |
| 23 Tool wall | painted outlines, 1.52 x 1.04 m | smith's rails, 1.6 m wide | five odd boards, leather loops, 1.72 x 1.03 m |
| 24 Sawbuck | pedal holds the log | three hacked crosses | bolts for pegs, one new arm |
| 25 Plank stack | drying stack, two boards being cut | used boards with nails | under an old sail with stones |
| 26 Offcuts | in a carrying cloth | kicked-over crate | four wired faggots on a cradle |
| 27 Kiln | two chambers, 3.8 x 2.1 m | bottle shape, 3.17 m high | iron bands, patched vault, 2.8 m high |
| 28 Potter's wheel | cast iron, treadle | kick wheel, muddy | timber table, new flywheel |
| 29 Drying rack | loose boards, half filled | sagging, one board down | three ladders with pegs |
| 30 Sailmaker's table | low, 3.6 x 1.5 m | pricked and waxed, bench | trestles, hinged leaf, 2.50 x 0.90 m |
| 31 Sailcloth | open bolt on a horse | muddy mainsail, 3.24 m | mended roll with spare strips, 2.27 m |
| 32 Sail panel | in a roller frame | torn, salt lines | four cloths, reefed |
| 33 Tailor's form | coat being fitted | burst seam, straw | pieced cover, foot in a crate |
| 34 Loom | rug half finished | stones as weights | two rollers, one new |
| 35 Spools | tray with hand winder | dented tin, tangled | board with carved pegs |
| 36 Leather table | hide clamped for scraping | sloping, lead gutter | lead top with soldered patches |
| 37 Clamp bench | boat rib in clamps | anvil and leg vise | clamp rack, leather pads |
| 38 Small parts | open sloped bins | sheet-iron drawers, one missing | fifteen odd drawers, jar rail |
| 39 Task lamp | slides on a brass rail | caged hand lamp | splinted arm, new flex |
| 40 Hood | glass sides, on a bench | greasy, on chains | patched, new duct, on a wall |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1821_BenchInUse_PlaningStop | primary | 2.3 x 1.54 x 1.04 | one-off | 36,812 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1822_ToolTrolley_FiveDrawers | primary | 0.91 x 0.73 x 0.99 | one-off | 43,788 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1823_ShadowBoard_ThreeOut | primary | 1.52 x 0.11 x 1.23 | one-off | 37,872 | 2 | wall plane, middle of the lower frame edge; hang it with that edge at 0.95 m |
| ORRA-1824_FootClampSawbuck_LogInWork | primary | 1.77 x 1.06 x 1.18 | one-off | 13,186 | 4 | centre between the two crosses at ground level; the worker stands on -Y (Unreal: +Y) |
| ORRA-1825_StickeredStack_TwoBoardsMarked | primary | 2.76 x 1.98 x 0.55 | one-off | 44,770 | 4 | ground level, middle of the front edge of the stack; the trestles stand on -Y (Unreal: +Y) |
| ORRA-1826_OffcutSling_RopeHandles | primary | 0.98 x 0.53 x 0.37 | one-off | 13,444 | 1 | centre of the bundle on the floor; the sticks lie along X |
| ORRA-1827_StepKiln_TwoChambers | primary | 4.52 x 2.76 x 2.68 | one-off | 20,314 | 5 | ground level, middle of the kiln; it climbs towards +X |
| ORRA-1828_IronWheel_ThrowingBowl | primary | 1.14 x 1.27 x 0.84 | one-off | 12,634 | 5 | centre of the wheel at floor level; the potter sits on -Y (Unreal: +Y) |
| ORRA-1829_WareBoardRack_HalfFilled | primary | 1.77 x 0.79 x 1.65 | one-off | 51,084 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1830_LowCuttingTable_PanelLaid | primary | 3.6 x 2.01 x 0.66 | one-off | 44,348 | 9 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1831_OpenBolt_OnHorse | primary | 1.89 x 0.96 x 1 | one-off | 22,660 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1832_RollerFrame_PatchHalfSewn | primary | 1.8 x 1.02 x 1.86 | one-off | 43,408 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1833_FormAtWork_PinnedCoat | primary | 1.37 x 0.57 x 1.7 | one-off | 34,232 | 3 | axis of the stand at floor level; the open front of the coat looks to -Y (Unreal: +Y) |
| ORRA-1834_UprightLoom_HalfRug | primary | 2.03 x 1.18 x 1.96 | one-off | 46,098 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1835_SpoolTray_HandWinder | primary | 0.72 x 0.4 x 0.19 | one-off | 16,560 | 4 | centre of the base at ground level |
| ORRA-1836_HideTable_ClampedHide | primary | 1.85 x 1.54 x 0.95 | one-off | 43,876 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1837_ClampBench_BoatRib | primary | 2 x 0.85 x 1.03 | one-off | 27,026 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1838_SlopedBins_SortingBoard | primary | 1.09 x 0.58 x 1.3 | one-off | 42,236 | 3 | floor, middle of the back edge, which stands against a wall |
| ORRA-1839_RailLamp_TwoJoints | primary | 1.25 x 0.75 x 0.42 | one-off | 12,504 | 2 | wall plane, middle of the rail; hang the rail 0.55 m above the bench top |
| ORRA-1840_BenchHood_GlassSides | primary | 1.39 x 0.71 x 1.19 | one-off | 12,984 | 5 | wall plane, middle, bottom edge; it stands on a bench 0.7 m deep or deeper |
| ORRA-2321_BatteredBench_SawnEdge | primary | 2.01 x 0.97 x 0.99 | one-off | 22,358 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2322_ScuffedLocker_DentedDoors | primary | 0.93 x 0.94 x 2.12 | one-off | 43,848 | 3 | floor, middle of the back edge, which stands against a wall |
| ORRA-2323_GreasyRail_SmithTools | primary | 1.62 x 0.21 x 1.26 | one-off | 25,096 | 3 | wall plane, middle of the lower edge; hang it with that edge at 0.95 m |
| ORRA-2324_HackedSawbuck_ThreeCrosses | primary | 2.27 x 1.07 x 0.98 | one-off | 16,972 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2325_UsedBoards_NailsStanding | primary | 2.59 x 1.16 x 0.44 | one-off | 21,654 | 2 | ground level, middle of the front edge of the stack |
| ORRA-2326_KickedOffcuts_BrokenCrate | primary | 1.41 x 0.9 x 0.33 | one-off | 20,712 | 2 | on the floor, middle of the heap |
| ORRA-2327_BottleKiln_GlazeRuns | primary | 3.17 x 2.59 x 3.17 | one-off | 67,590 | 4 | centre of the kiln at ground level; the door looks to -Y (Unreal: +Y) |
| ORRA-2328_KickWheel_MudSplashed | primary | 1.43 x 1.19 x 0.94 | one-off | 24,980 | 9 | floor, middle of the frame; the potter sits on the board at -X and looks along +X |
| ORRA-2329_ClayCakedRack_BoardSlipped | primary | 1.84 x 1.14 x 1.88 | one-off | 44,744 | 2 | floor, middle of the rack; back towards +Y |
| ORRA-2330_NeedleTable_WaxAndCuts | primary | 2.5 x 1.59 x 0.89 | one-off | 34,962 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2331_MuddyRoll_FourLashings | primary | 3.24 x 0.54 x 0.57 | one-off | 29,304 | 2 | ground level, middle of the roll |
| ORRA-2332_TornPanel_SaltLines | primary | 2.44 x 0.13 x 2.51 | one-off | 59,232 | 0 | axis of the beam, middle; hang the beam 2.3 m above the floor |
| ORRA-2333_BurstForm_StrawOut | primary | 0.73 x 0.67 x 1.7 | one-off | 17,716 | 3 | axis of the stand at floor level; the chest looks to -Y (Unreal: +Y) |
| ORRA-2334_StoneLoom_WarpWeights | primary | 1.94 x 0.61 x 1.99 | one-off | 28,592 | 4 | floor, middle, against the wall: the tops of both posts touch the wall at y = +0.07 m |
| ORRA-2335_DentedTin_TangledSpools | primary | 0.58 x 0.5 x 0.21 | one-off | 24,716 | 2 | centre of the base, resting on a table |
| ORRA-2336_DrainingTable_LeadGutter | primary | 2.33 x 1.32 x 1.13 | one-off | 43,594 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2337_AnvilTable_LegVise | primary | 1.64 x 1.03 x 0.89 | one-off | 30,164 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2338_IronDrawers_OneMissing | primary | 0.8 x 0.69 x 1.18 | one-off | 62,488 | 2 | floor, middle of the back edge, which stands against a wall |
| ORRA-2339_CagedHandLamp_LongCable | primary | 0.37 x 0.22 x 0.82 | one-off | 10,004 | 1 | ceiling, point of the hook; the guard ends 0.42 m below it |
| ORRA-2340_GreasyHood_CopperPatch | primary | 1.93 x 1.11 x 1.82 | one-off | 56,458 | 5 | middle of the hood, lower edge; hang it with that edge at 2.05 m, chains go up another 1.52 m |
| ORRA-2821_KeyedBench_NewViseJaw | primary | 2.03 x 1 x 0.99 | one-off | 28,400 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2822_WallCabinet_NewBackAndDoor | primary | 1.4 x 0.77 x 0.93 | one-off | 34,676 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y), bottom edge; hang the cabinet 0.95 to 1.05 m above the floor |
| ORRA-2823_FiveBoardToolWall_LeatherLoops | primary | 1.72 x 0.19 x 1.12 | one-off | 26,078 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y), bottom edge; hang the board 0.95 m above the floor |
| ORRA-2824_BoltedSawbuck_NewArm | primary | 1.87 x 1.95 x 1.06 | one-off | 12,074 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2825_CoveredStack_SailAndStones | primary | 3.15 x 1.07 x 0.63 | one-off | 74,000 | 1 | ground level, middle of the stack |
| ORRA-2826_WiredFaggots_OnCradle | primary | 0.91 x 1.04 x 0.84 | one-off | 51,636 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2827_BandedKiln_PatchedVault | primary | 2.7 x 2.69 x 2.83 | one-off | 27,518 | 3 | ground level, middle of the front; the fire door looks to -Y (Unreal: +Y) |
| ORRA-2828_TreadleWheel_NewFlywheel | primary | 1.14 x 1.54 x 0.95 | one-off | 26,514 | 8 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2829_PegLadderRack_NewPegs | primary | 1.85 x 0.59 x 1.92 | one-off | 44,322 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2830_TrestleTable_HingedLeaf | primary | 2.55 x 0.92 x 0.88 | one-off | 53,532 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2831_MendedBundle_SpareStrips | primary | 2.28 x 0.6 x 0.63 | one-off | 29,720 | 4 | ground level, middle of the bundle |
| ORRA-2832_PatchworkPanel_Reefed | primary | 2.62 x 0.18 x 2.24 | one-off | 64,886 | 2 | middle of the yard; the rings that hang on hooks are 0.66 m above it |
| ORRA-2833_RecoveredForm_CrateFoot | primary | 0.48 x 0.48 x 1.7 | one-off | 61,916 | 3 | axis of the post at floor level; the chest looks to -Y (Unreal: +Y) |
| ORRA-2834_RollerLoom_NewLowerBeam | primary | 1.82 x 1.27 x 1.86 | one-off | 41,900 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2835_SpoolBoard_CarvedPegs | primary | 0.98 x 0.15 x 0.68 | one-off | 28,128 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y), bottom edge; hang the board about 1.2 m above the floor |
| ORRA-2836_LeadTopTable_SolderedPatches | primary | 2.06 x 0.9 x 0.91 | one-off | 43,776 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2837_ClampRackBench_LeatherPads | primary | 1.7 x 0.85 x 1.63 | one-off | 52,060 | 7 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2838_MixedDrawers_JarRail | primary | 0.89 x 0.38 x 0.8 | one-off | 31,414 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), 0.11 m below the lowest jar; hang it so that the pivot is about 0.9 m above the floor |
| ORRA-2839_SplintedLamp_ClothFlex | primary | 0.51 x 0.37 x 0.8 | one-off | 22,460 | 4 | bench top, 0.05 m behind the front edge; the clamp goes 0.15 m below it |
| ORRA-2840_PatchedHood_NewDuct | primary | 1.54 x 0.84 x 1.76 | one-off | 36,972 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the hood; hang it 1.9 m or more above the floor |

### Notes per asset

* **ORRA-1821_BenchInUse_PlaningStop**: Bench on two sled-foot frames with a board being planed: stop, two holdfasts, plane in mid stroke, tools kept in the well at the back. 2.30 x 0.68 m, top at 0.88 m. The duckboard in front, 1.70 x 0.62 m, marks the place of the worker: keep 1 m free there and 0.6 m at both ends for long boards.
* **ORRA-1822_ToolTrolley_FiveDrawers**: Tool trolley that stands beside the bench: chisels and files upright in a rack, plane and mallet in the tray, five drawers, two of them open with tools in felt-lined places. 0.78 x 0.48 m, 0.90 m high, push bar on +X. Pull-out drawers need 0.5 m in front. Drawers and wheels do not move.
* **ORRA-1823_ShadowBoard_ThreeOut**: Tool board with the outline of every tool painted on it, 1.52 x 1.04 m. Three outlines are empty: a hammer, a drawknife and one chisel are in use somewhere. A narrow shelf below holds tins, twine and a whetstone.
* **ORRA-1824_FootClampSawbuck_LogInWork**: Sawbuck for one person: a foot on the pedal pulls the arm down and holds the log, so both hands stay on the saw. A log of 1.4 m, the bow saw in its cut, three cut rounds and a fourth beside them. 0.84 m wide without the log, 1.05 m high. Keep 1 m free on the worker's side and 0.8 m beyond the end of the log.
* **ORRA-1825_StickeredStack_TwoBoardsMarked**: Fresh planks stacked with strips of wood between the layers so that they dry, and two boards on low trestles being marked and cut to length. Stack 2.6 x 0.76 m, 0.41 m high; the whole layout is 1.9 m deep. Keep 0.9 m free in front of the trestles, where the worker stands; from the stack to the trestles it is one step.
* **ORRA-1826_OffcutSling_RopeHandles**: Carrying cloth of old sail with two rope handles, filled with clean offcuts for the stove; two have dropped beside it. 0.46 m wide, sticks up to 0.64 m, 0.42 m high with the handles.
* **ORRA-1827_StepKiln_TwoChambers**: Climbing kiln with two chambers, being fired: glowing firebox at the low end, the upper chamber bricked up, the lower one with an iron door, chimney at the high end. Kiln 3.8 x 2.1 m, 4.5 x 2.8 m with the firewood and the pots around it, chimney 2.62 m high. Keep 1.2 m free in front of the firebox and nothing that burns within 1 m. The glow is a material, not a light.
* **ORRA-1828_IronWheel_ThrowingBowl**: Cast-iron potter's wheel with a treadle and a flywheel below the splash pan; a wet bowl stands on the wheel head, water, sponge and rib lie on the side tray, stool in front. Wheel head at 0.715 m, 1.02 m wide with the tray, 1.3 m deep with the stool. Keep 0.6 m free behind the stool. Nothing turns.
* **ORRA-1829_WareBoardRack_HalfFilled**: Rack for loose ware boards between two A-frames, half filled: crocks, bowls, cups and small jugs still damp from the wheel. One board has been pulled 0.2 m forward to be unloaded, an empty one leans at the side. 1.52 m wide, 0.66 m deep, 1.65 m high. Leave 1.2 m in front for a person with a board in their arms.
* **ORRA-1830_LowCuttingTable_PanelLaid**: Low, wide table for cutting out sails, worked from both long sides, kneeling or sitting on the edge: 3.6 x 1.5 m, top at 0.52 m. A panel is laid out under a batten held by lead weights, its curve drawn with chalk line and marked with a rule; shears, a cushion for the knees, cloth rolls below. Keep 1 m free on both long sides.
* **ORRA-1831_OpenBolt_OnHorse**: Bolt of new sailcloth on a horse, pulled out to the floor with the cutting line marked in chalk; two more rolls lie on the lower rails, the shears hang at the end of the bar. 1.9 m wide, 1.0 m high, cloth 1.2 m wide. Pull it out to the front: keep 1.5 m free there.
* **ORRA-1832_RollerFrame_PatchHalfSewn**: Frame with two rollers that stretches a piece of sail while it is mended: a pale patch is sewn on three sides and pinned on the fourth, needle and thread hang from the last stitch, further holes are ringed. 1.8 x 0.72 m, 1.86 m high; bench and basket stand in front, 0.7 m deep. The rollers do not turn.
* **ORRA-1833_FormAtWork_PinnedCoat**: Tailor's form with a coat being fitted: lining under the slate-blue cloth, one sleeve set in, the other on the small round table beside it with shears, thread and pin cushion; pins along both fronts, a tape round the neck. 1.63 m high, 1.4 m wide with the table. Leave 0.7 m free all round the form.
* **ORRA-1834_UprightLoom_HalfRug**: Upright rug loom with a rug half finished: warp between two beams, shed stick and heddle rod, bobbins hanging where the weaver stopped, bench with cushion and beater, basket of yarn. 1.95 m wide with the basket, 1.96 m high, 1.2 m deep with the bench. Leave 0.6 m behind the bench. The pattern is plain bands and lozenges without meaning.
* **ORRA-1835_SpoolTray_HandWinder**: Tray with ten spools on pegs, all wound to a different level, and a small hand winder with a crank that is filling one from a cone. 0.68 x 0.40 m, 0.21 m high. For a sewing table or a loom bench. The crank does not turn.
* **ORRA-1836_HideTable_ClampedHide**: Table where hides are scraped, seen from the outside of the trade only: a wet hide held by a clamped bar, two-handled knife, tub, bucket, apron on the end, duckboard to stand on. 1.80 x 0.80 m, top at 0.84 m. Keep 1 m free in front of the board. No blood and no animal parts.
* **ORRA-1837_ClampBench_BoatRib**: Clamp bench with a new boat rib on it: three thin strips glued round blocks and pulled tight by four screw clamps, glue pot and brush beside it. 2.0 x 0.62 m, top at 0.84 m. It is worked from both long sides: keep 0.9 m free on each.
* **ORRA-1838_SlopedBins_SortingBoard**: Open bins with sloped floors for small parts: twenty-five compartments, each with a picture label of what is in it, and a narrow sorting board in front. 1.08 x 0.58 m, 1.30 m high, back against a wall. Parts can be picked without pulling a drawer.
* **ORRA-1839_RailLamp_TwoJoints**: Bench lamp on a brass rail: the slide goes along 1.2 m of bench, two joints carry the shade 0.6 m out from the wall. Enamelled shade, cloth-covered cable. The bulb is an emissive material; place a spot light at `light`. One mesh, posed; the arm does not move.
* **ORRA-1840_BenchHood_GlassSides**: Bench hood for glue, varnish and soldering: glass sides and a sloping front pane keep the draught off, a copper hood with a damper draws the fumes away. Stands on a bench against a wall; opening in front 1.3 x 0.20 m, 1.36 m wide, 0.70 m deep, duct 0.18 m wide at the top. The glass needs a translucent material.
* **ORRA-2321_BatteredBench_SawnEdge**: Old bench of two thick slabs on log legs, 1.96 x 0.66 m, top at 0.82 m: hollows where people have worked for years, saw cuts along the front edge, burn marks, paint, iron dogs over the split, an iron vise. Hollows are modelled, up to 14 mm deep. Collision is flat at 0.82 m.
* **ORRA-2322_ScuffedLocker_DentedDoors**: Sheet-iron locker for tools and rags, green paint worn down to the metal, doors dented where carts have hit them; the right door hangs open and does not close any more. 0.92 x 0.46 m, 1.86 m high, 2.1 m with the crate on top. The open door reaches 0.45 m into the room. Doors do not move.
* **ORRA-2323_GreasyRail_SmithTools**: Tool wall of a smithy: sooty boards, two flat iron rails polished by use, tongs, hammers, punches, files and a leather apron hung straight on the iron. 1.6 m wide, 0.9 m high, the apron hangs 0.35 m lower. Black smears mark where greasy hands reach.
* **ORRA-2324_HackedSawbuck_ThreeCrosses**: Sawbuck with three crosses for heavy logs, hacked by years of careless sawing: cuts on the upper arms, edges splintered, bark and sawdust all round. 1.25 m wide, 0.96 m high, log 1.75 m. Stand on either long side.
* **ORRA-2325_UsedBoards_NailsStanding**: Stack of boards that have been used before: odd lengths and widths, mortar and paint on them, nails still standing up, tied down with two ropes on three beams. About 2.7 x 0.7 m, 0.30 m high, two boards lean in front. The nails are not walkable ground.
* **ORRA-2326_KickedOffcuts_BrokenCrate**: Crate of offcuts that somebody has kicked over: one end is broken out, pieces with old paint and nails lie across the floor. 1.4 x 0.85 m, crate 0.30 m high. One mesh; the pieces cannot be picked up singly.
* **ORRA-2327_BottleKiln_GlazeRuns**: Bottle-shaped kiln that has been fired for many years: soot above the door and on the neck, glaze runs, three tightened iron bands, two fire mouths, a sooty brick lining behind the doorway, the doorway half closed with loose bricks. 3.17 m high, 2.3 m across, 3.2 x 2.6 m with the shelves, bricks and wood beside it. It is not hot and has no light in it. The doorway is a niche 0.25 m deep, not a room.
* **ORRA-2328_KickWheel_MudSplashed**: Kick wheel in a heavy timber frame: the potter sits on the sloping board and turns the stone wheel below with the foot. Clay everywhere: splashed boards, runs, a dried puddle on the floor. 1.36 m long, 0.84 m deep, wheel head at 0.775 m, seat about 0.89 m. Nothing turns.
* **ORRA-2329_ClayCakedRack_BoardSlipped**: Drying rack that has carried too much: boards sag by 2 to 5 cm, dried clay hangs from their edges, one board has slipped and leans on the floor, shards of the pots that were on it lie in front. 1.8 m wide, 0.55 m deep, 1.88 m high, 0.7 m more in front for the fallen board. Shards are not walkable.
* **ORRA-2330_NeedleTable_WaxAndCuts**: Old sail loft table: thousands of needle pricks and knife cuts, wax spots round a burnt-down candle, scraps of canvas, palm, needles and shears; bench in front. Table 2.5 x 1.04 m, top at 0.80 m, bench 1.9 m long, seat at 0.44 m. Keep 0.6 m free behind the bench. No flame.
* **ORRA-2331_MuddyRoll_FourLashings**: Used mainsail rolled up wet and lashed with four ropes, one of them tarred: mud and clay on it, layers fraying at the ends, a seam sewn up in a hurry. On two skids. 3.24 m long, 0.5 m wide, 0.56 m high.
* **ORRA-2332_TornPanel_SaltLines**: Torn sail hung on a beam to be looked over: a long tear from the foot up to the middle, a worn hole, one old patch, white tide lines where salt water has dried. 2.44 m along the beam, 2.05 m of cloth, two ropes 0.45 m up. Two-sided thin mesh, no collision; it does not blow in the wind.
* **ORRA-2333_BurstForm_StrawOut**: Tailor's form worn out in use: a seam at the hip has burst and straw comes out, stains, a dent under the arm, pins left in it. Cast-iron foot, height clamp. 1.64 m high, foot 0.34 m across. ORRA-1833 is the form at work, ORRA-2833 the repaired one.
* **ORRA-2334_StoneLoom_WarpWeights**: Old upright loom without a lower beam: the warp is pulled straight by stones and fired clay rings, the cloth is woven from the top downwards. Posts lean against the wall, worn pale where hands take hold. Cloth 1.06 m wide and two thirds of a metre done. 1.84 m wide over the beam, 1.99 m high. Plain bands, no sign or emblem.
* **ORRA-2335_DentedTin_TangledSpools**: Biscuit tin that has become the thread box: dented, paint knocked off, fourteen spools thrown in anyhow with their ends in one tangle, two more in front with a small pair of shears. Tin 31 x 21 cm, 8.5 cm high; 0.58 x 0.50 m with the loose things. One mesh.
* **ORRA-2336_DrainingTable_LeadGutter**: Draining table of a tannery after years of wet work: sloping boards stained by bark liquor, wet hides thrown on it, a lead gutter that runs into a tub, buckets below, a hide hung on the back. 2.33 m wide with the tub, table 0.95 m deep, 1.3 m with the tub in front, front edge at 0.90 m. Nothing on it shows an animal's shape.
* **ORRA-2337_AnvilTable_LegVise**: Low repair table for heavy work: 13 cm of timber on short thick legs, a small anvil stapled down, a leg vise reaching to the floor, a chain clamp, hammer marks and burns all over. 1.60 x 0.72 m, top at 0.72 m, anvil face at 0.88 m. Vise and clamp are posed, they do not move.
* **ORRA-2338_IronDrawers_OneMissing**: Sheet-iron cabinet for screws, washers and fittings: twenty-three small drawers with label holders, one drawer missing, one left open, paint rubbed off round the pulls. 0.74 x 0.36 m, 0.98 m high, 1.2 m with the oil can. The open drawer reaches 0.17 m out. Labels carry no writing. Drawers do not move.
* **ORRA-2339_CagedHandLamp_LongCable**: Hand lamp of a repair shop on a ceiling hook: wire cage pushed in where it was dropped, half a tin shade, worn grip, a long cable with a taped place and a plug hanging free. The lamp is 0.42 m long, the cable hangs to 0.78 m. Glass and bulb are own materials; place a point light at `light`. One mesh.
* **ORRA-2340_GreasyHood_CopperPatch**: Wide sheet-iron hood over a forge or a solder bench, black with grease along the lip, dented where long bars have hit it, copper patch riveted on the bend of the pipe. Hangs on four chains. 1.93 x 1.08 m, cone 0.62 m high, pipe 0.29 m wide, chains up to 1.52 m above the lip. Collision is on the hood only.
* **ORRA-2821_KeyedBench_NewViseJaw**: Old bench that has been repaired for three generations: a crack in the top held by wooden keys and side straps, inlaid patches, iron along both ends, one leg with a new foot under bolted plates, a new jaw on the old vise screw. 2.0 x 0.66 m, top at 0.86 m. The vise does not move.
* **ORRA-2822_WallCabinet_NewBackAndDoor**: Tool cabinet on the wall, doors open: the back has been renewed with odd boards, the right door has a new panel and long straps, one drawer is new. Saw, brace, chisels and square on a rail, more tools inside the doors. 1.04 m wide closed, 0.24 m deep, 0.92 m high; open it is 1.40 m wide and the doors reach 0.75 m out from the wall. They do not move and have no collision of their own.
* **ORRA-2823_FiveBoardToolWall_LeatherLoops**: Tool wall made of five boards from five different places, two of them pieced. Worn pegs next to new ones, and leather straps nailed down in loops for chisels, files, hammers and pliers. Saw, brace, a coil of rope, a small apron and a cap hang on the pegs. 1.72 x 1.03 m, tools stand 0.15 m out.
* **ORRA-2824_BoltedSawbuck_NewArm**: Sawbuck that has been taken apart and put together again: threaded bolts with washers instead of pegs, one new pale arm, a splint on the cracked rail, a strap and a rope binding on the old arms. A birch log lies in it, a long saw leans at the side. 1.04 m long, 1.03 m high, log 1.66 m.
* **ORRA-2825_CoveredStack_SailAndStones**: Old and new boards under an old patched sail: stones lie on it and hang on ropes at both sides, so the wind does not lift it. The stack stands on three beams on flat stones and shows its board ends on the right. 3.1 m long, 1.0 m wide with the stones, 0.60 m high.
* **ORRA-2826_WiredFaggots_OnCradle**: Offcuts tied with wire into four faggots, 0.62 m long, on a small cradle: old crossed legs, one new leg and a new rail. The ends show old, new, painted and barked wood. 0.91 x 1.04 m, 0.83 m high. Kindling for the kiln ORRA-2827.
* **ORRA-2827_BandedKiln_PatchedVault**: Low vaulted kiln that has been bound with iron: six uprights with tie rods over the vault, a flat band across the front, hoops on the chimney. Part of the vault and the crown of the fire arch are new brick. The iron door stands beside the opening, embers glow inside (emissive material). 1.9 m wide with the uprights, 2.7 m with the door beside it, 2.05 m deep, 2.8 m high with the pot.
* **ORRA-2828_TreadleWheel_NewFlywheel**: Treadle wheel that has got a new flywheel: pale spoked wheel with an iron tyre and four lead weights, driven by the old crank and foot board. One leg has a new foot, an iron angle holds the front corner, one rail and the cross beam are new. A jar stands on the head. 1.13 x 0.95 m without the bench, table at 0.65 m, wheel head at 0.76 m. The wheel does not turn.
* **ORRA-2829_PegLadderRack_NewPegs**: Drying rack made of three ladders: round pegs go through the posts and carry loose boards that a potter can lift off full. Several pegs and boards are new, one post has a new foot, a new brace runs across the back. Nine boards of ware in different stages, one place is empty. 1.75 m wide, 0.6 m deep, 1.92 m high.
* **ORRA-2830_TrestleTable_HingedLeaf**: Sailmaker's table on trestles that has been made longer: a new leaf of pale boards hangs on three iron hinges at the right end, two struts for it lie ready. Inlaid pieces and two keys in the old top, one new trestle leg. A patched piece of sail lies on it with shears, wax and palm. 2.50 x 0.90 m, top at 0.80 m; the leaf would add 0.62 m. The leaf does not move.
* **ORRA-2831_MendedBundle_SpareStrips**: Sail that has been mended many times, rolled up with its patches showing: four kinds of cloth, sewn round with waxed thread. Two leather straps with brass buckles, a new rope in the middle, three small rolls of spare cloth tied on top. Lies on two saddles with wedges. 2.27 m long, 0.6 m deep, 0.63 m high.
* **ORRA-2832_PatchworkPanel_Reefed**: Repair panel sewn together from four cloths and patched in five places. The lower part is rolled up and tied with five reef lines. The yard is an old and a new spar, laid over each other and lashed. 2.62 m wide, 1.52 m from the yard to the lower edge, 2.2 m high with the hanging ropes.
* **ORRA-2833_RecoveredForm_CrateFoot**: Tailor's form with a new cover pieced from scraps of linen and wool, every seam whipped by hand. The turned foot is gone: the old post stands in a small crate full of stones, held by a new block and batten. 1.63 m high, crate 0.48 x 0.48 m. Plain cloth colours, no sign or emblem.
* **ORRA-2834_RollerLoom_NewLowerBeam**: Upright loom with two rollers on sledge feet. The lower roller and one foot are new, the right post has a new lower end, ratchets and brackets are iron. The cloth grows from the bottom upwards in plain bands, bobbins hang in the threads. Bench with one new leg and a basket of yarn. 1.82 m wide over the rollers, 1.86 m high, 1.3 m deep with the bench. Nothing turns.
* **ORRA-2835_SpoolBoard_CarvedPegs**: Spool board made of three old boards and two battens: eighteen pegs, each cut by hand, a few replaced with pale ones. Spools and balls of yarn on them, two pegs free, a narrow new shelf below with shears. 0.98 x 0.62 m, 0.68 m with the hanging ropes, stands 0.15 m out.
* **ORRA-2836_LeadTopTable_SolderedPatches**: Leather worker's table covered with sheet lead, turned down over the edge and nailed. Three worn places have soldered patches, one leg has a new foot, the front rail is new. A hide lies on top, a tub, two crocks and three rolled hides below. 2.05 x 0.90 m, top at 0.86 m.
* **ORRA-2837_ClampRackBench_LeatherPads**: Clamping bench with a rack at the back: six bar clamps and three screw clamps of different age, a wooden twin-screw clamp on a glued frame, leather pads that keep the wood from being marked. One leg has a new foot, one rail and one rack bar are new. 1.70 x 0.73 m, top at 0.86 m, rack 1.62 m high.
* **ORRA-2838_MixedDrawers_JarRail**: Wall cabinet with fifteen small drawers whose fronts come from old furniture, tins and new wood; pulls are knobs, rings and a bone toggle. Below it a new rail with six jars that hang from their lids and hold nails, screws and rivets. The right side board is new. 0.89 x 0.27 m, 0.71 m high from the jars to the straps; the spout of the oil can on top reaches 0.80 m. Labels carry no writing. Drawers do not move.
* **ORRA-2839_SplintedLamp_ClothFlex**: Jointed bench lamp that has been repaired more than once: the lower arm is splinted with a piece of wood and bound with cord, the shade has a copper patch with four rivets, the cable is new cloth-covered flex. Screw clamp for a bench edge up to 5 cm thick. 0.70 m high above the bench. Place a spot light at `light`. The arms do not move.
* **ORRA-2840_PatchedHood_NewDuct**: Sheet-copper hood against a wall that has been mended for years: four riveted patches in copper and lead, the right side replaced by a green iron sheet, a new iron duct slipped over the old stump. Two chains and a wall clamp hold it, a damper lever sits on the duct. 1.53 m wide, 0.84 m deep, 1.76 m high with the duct, whose centre is 0.19 m from the wall.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile_Replaced | 1.0 | 1024 px | 1.28 x 0.98 x 0.82, everywhere |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FlourHeap_Sawdust | 0.4 | 512 px | 0.88 x 0.66 x 0.42, everywhere |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_SlateBlue | 0.5 | 1024 px | 0.3 x 0.43 x 0.56, everywhere |
| M_BM_GlazedCream_White | 0.5 | 1024 px | 1.22 x 1.26 x 1.32, everywhere |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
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
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Greyed | 1.0 | 1024 px | 0.5 x 0.49 x 0.48, everywhere |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenOat_TeaStain | 1.0 | 1024 px | 0.62 x 0.47 x 0.33, everywhere |
| M_BM_LinenOat_Washed | 1.0 | 1024 px | 1.1 x 1.14 x 1.18, everywhere |
| M_BM_LinenQuilted_Clay | 0.36 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenQuilted_Ochre | 0.36 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenQuilted_Sage | 0.36 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_OvenBrick_Sooted | 0.5 | 1024 px | 0.34 x 0.3 x 0.29, everywhere |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedBlue | 0.125 | 512 px | 0.3 x 0.46 x 0.62, everywhere |
| M_BM_RopeFibre_DyedGreen | 0.125 | 512 px | 0.46 x 0.62 x 0.36, everywhere |
| M_BM_RopeFibre_DyedOchre | 0.125 | 512 px | 1.3 x 0.82 x 0.3, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_RopeFibre_Tarred | 0.125 | 512 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_RugWalked | 1.5 | 2048 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SailTanned_Salted | 1.0 | 1024 px | 1.55 x 2.3 x 2.6, everywhere |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Charred | 2.0 | 2048 px | 0.17 x 0.15 x 0.145, everywhere |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WetClay | 0.5 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolKnit_Clay | 0.24 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_WoolKnit_Sage | 0.24 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_WoolKnit_Slate | 0.24 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 29 passed clean, 31 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1823_ShadowBoard_ThreeOut: texel_density: M_BM_DyedClothAtlas: 2.84x the density its 1.0 m tile implies
* ORRA-1824_FootClampSawbuck_LogInWork: texel_density: M_BM_RopeFibre: 2.81x the density its 0.125 m tile implies
* ORRA-1826_OffcutSling_RopeHandles: texel_density: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies
* ORRA-1831_OpenBolt_OnHorse: texel_density: M_BM_RopeFibre: 4.29x the density its 0.125 m tile implies
* ORRA-1832_RollerFrame_PatchHalfSewn: texel_density: M_BM_DyedClothAtlas: 2.64x the density its 1.0 m tile implies
* ORRA-1833_FormAtWork_PinnedCoat: texel_density: M_BM_DyedClothAtlas: 3.94x the density its 1.0 m tile implies
* ORRA-1834_UprightLoom_HalfRug: texel_density: M_BM_DyedClothAtlas: 2.56x the density its 1.0 m tile implies
* ORRA-1835_SpoolTray_HandWinder: texel_density: M_BM_DyedClothAtlas: 2.17x the density its 1.0 m tile implies
* ORRA-1838_SlopedBins_SortingBoard: uv_area: 330 of 42236 triangles (0.78%) have no UV area
* ORRA-1839_RailLamp_TwoJoints: texel_density: M_BM_RopeFibre: 3.77x the density its 0.125 m tile implies
* ORRA-2325_UsedBoards_NailsStanding: texel_density: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies
* ORRA-2327_BottleKiln_GlazeRuns: texel_density: M_BM_LimestoneWeathered: 4.77x the density its 2.0 m tile implies
* ORRA-2330_NeedleTable_WaxAndCuts: texel_density: M_BM_OvenBrick_Sooted: 0.5x the density its 0.5 m tile implies; M_BM_DyedClothAtlas: 3.22x the density its 1.0 m tile implies
* ORRA-2330_NeedleTable_WaxAndCuts: degenerate_triangles: 52 of 34962 triangles have (near) zero area
* ORRA-2331_MuddyRoll_FourLashings: texel_density: M_BM_RopeFibre: 2.61x the density its 0.125 m tile implies
* ORRA-2332_TornPanel_SaltLines: uv_area: 648 of 59232 triangles (1.09%) have no UV area
* ORRA-2332_TornPanel_SaltLines: texel_density: M_BM_RopeFibre: 3.35x the density its 0.125 m tile implies
* ORRA-2334_StoneLoom_WarpWeights: texel_density: M_BM_DyedClothAtlas: 2.15x the density its 1.0 m tile implies
* ORRA-2335_DentedTin_TangledSpools: texel_density: M_BM_DyedClothAtlas: 3.9x the density its 1.0 m tile implies
* ORRA-2336_DrainingTable_LeadGutter: texel_density: M_BM_LeatherTan_Raw: 0.497x the density its 0.5 m tile implies
* ORRA-2821_KeyedBench_NewViseJaw: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies
* ORRA-2823_FiveBoardToolWall_LeatherLoops: texel_density: M_BM_RopeFibre: 2.7x the density its 0.125 m tile implies
* ORRA-2824_BoltedSawbuck_NewArm: texel_density: M_BM_RopeFibre: 3.25x the density its 0.125 m tile implies
* ORRA-2825_CoveredStack_SailAndStones: texel_density: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies
* ORRA-2830_TrestleTable_HingedLeaf: texel_density: M_BM_DyedClothAtlas: 2.56x the density its 1.0 m tile implies
* ORRA-2831_MendedBundle_SpareStrips: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-2832_PatchworkPanel_Reefed: texel_density: M_BM_RopeFibre: 3.39x the density its 0.125 m tile implies
* ORRA-2833_RecoveredForm_CrateFoot: texel_density: M_BM_RopeFibre: 3.7x the density its 0.125 m tile implies
* ORRA-2834_RollerLoom_NewLowerBeam: texel_density: M_BM_RopeFibre: 3.86x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 2.56x the density its 1.0 m tile implies
* ORRA-2835_SpoolBoard_CarvedPegs: texel_density: M_BM_DyedClothAtlas: 2.71x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.42x the density its 0.125 m tile implies
* ORRA-2836_LeadTopTable_SolderedPatches: texel_density: M_BM_CopperPipe: 0.485x the density its 0.5 m tile implies; M_BM_LeatherTan_Raw: 0.499x the density its 0.5 m tile implies
* ORRA-2838_MixedDrawers_JarRail: pivot: origin is 0.110 m outside the bounds
* ORRA-2839_SplintedLamp_ClothFlex: texel_density: M_BM_RopeFibre: 4.88x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Glow:** `M_BM_LampGlow` (bulbs, fire in `1827` and `2827`) is emissive. No piece has a light of its own; lamps have the point `light`.
* **Water** in the tubs and buckets uses `M_BM_WaterFilm` or the project's own still-water material.
* **Cloth:** the sail panels `2332` and `2832` are thin closed sheets. They are opaque as delivered.
* Slots ending in `_Replaced`, `_Tarred`, `_Washed`, `_TeaStain`, `_Salted` and similar are tints of one texture set each; a material instance with another colour is enough.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small and hanging pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors and windows are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 31 files carry a notice (texture finer or coarser than the nominal tile on a small part (29), uv area (2), degenerate triangles (1), pivot outside the body, on purpose (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Wheels, rollers, drawers, doors, vises and lamp arms are posed and part of one mesh.
* **Tools and small things are part of the piece.** The same half-planed board in two workshops is noticed at once: use each V4 piece once per place.
* **The clearances are advice for placing the pieces**, taken from the size of the work and a body of 0.72 m width. They were not walked in Unreal.
* **Hollows and dents are only in the visible mesh.** Bench tops collide as flat boxes, so a thing dropped into a hollow of `2321` floats up to 14 mm above it.
* **Heavy pieces:** none; no mesh has more than 100,000 triangles.
* Woven patterns and the picture labels of `1838` were drawn for this project. They stand for no group or belief in the story. If the project has its own signs, tell us and they change.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2331_MuddyRoll_FourLashings` and `2831_MendedBundle_SpareStrips`: the outer layer is closed at both ends of the roll; before, one could look in behind it. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2826_WiredFaggots_OnCradle`, `2827_BandedKiln_PatchedVault` and `2327_BottleKiln_GlazeRuns`: the sawn ends of the logs show end grain and rings; before, they carried the bark texture. `2327` and `2827` have one more material slot at the end of the list for these ends. In `2827` the mortar of the four chimney walls no longer shares a visible plane at the corners. Origin, size, connection points and collision are unchanged.
