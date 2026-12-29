# Batch_009 - Farms and gardens, lighting and street furniture

Forty families in two groups that Bellmouth uses side by side: rows 0201 to 0220 for fields, orchards and kitchen gardens, rows 0261 to 0280 for lamps,
benches and everything else that stands in a street or a yard. Five small companion meshes come with them.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). Pivot = centre at ground level, wall lamps = wall plane, hanging lamps = the hook.
* **Rows and beds run along X** in 2 m modules (vegetables, grain, vines, berries). Put rows end to end; the plants are spaced so the joint does not show.
* **Plants lean to +X**, because the sun of Bellmouth never moves. Turn +X of a row, trellis or greenhouse towards the sun.
* **Every lamp has a `light` point** in the manifest and a separate glowing material (`M_BM_LampGlow`). The mesh contains no light source: place a point light there.
* Moving parts are separate meshes: the gate leaf of 0215 and the bell of 0280. Their hinge points are in the manifest under `connections`.
* No sign in this batch carries readable text. The noticeboard, signpost and plaques use strokes and simple shapes, so nothing has to be translated or matches invented lore.

## What goes together

| Use | Pieces |
|---|---|
| Field and orchard | 0203, 0204, 0205, 0206, 0211 (water separate), 0213, 0214, 0215 with FieldGateLeaf, 0220 |
| Kitchen garden behind a house | 0201, 0202, 0207, 0208, 0209, 0210, 0212, 0216, 0217, 0218, 0219 |
| Main street and square | 0261, 0264, 0266, 0267, 0270, 0272, 0273, 0275, 0276 |
| Yards and courtyards | 0262, 0263, 0265, 0268, 0271, 0274, 0277, 0278, 0279 |
| Harbor and work gates | 0269, 0280 with ShiftBell |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0201_TimberVegetableBed | primary | 2.4 x 1.32 x 0.87 | 2.4 x 0 x 0 | 23,776 | 1 | centre of the base at ground level |
| ORRA-0202_StoneHerbBed | primary | 2.33 x 1.49 x 0.94 | one-off | 39,777 | 1 | centre of the base at ground level |
| ORRA-0203_FurrowedField | primary | 4 x 3.6 x 0.2 | 4 x 3.6 x 0 | 16,104 | 0 | middle of the start edge, at mean ground level |
| ORRA-0204_StubbleField | primary | 3.05 x 3 x 0.18 | 3 x 3 x 0 | 35,672 | 0 | middle of the start edge, at mean ground level |
| ORRA-0205_MatureGrainRow | primary | 2.58 x 0.86 x 1.24 | 2 x 0 x 0 | 38,961 | 0 | start of the row at ground level |
| ORRA-0206_YoungGrainRow | primary | 2.31 x 0.53 x 0.32 | 2 x 0 x 0 | 3,640 | 0 | start of the row at ground level |
| ORRA-0207_LeafyVegetableRow | primary | 2.14 x 0.4 x 0.56 | 2 x 0 x 0 | 4,416 | 0 | start of the row at ground level |
| ORRA-0208_BeanTrellis | primary | 2.06 x 0.87 x 2.41 | 2 x 0 x 0 | 27,212 | 1 | start of the row at ground level, centre line |
| ORRA-0209_BerryCaneRow | primary | 2.28 x 1.55 x 2.03 | 2.4 x 0 x 0 | 20,956 | 1 | start of the row at ground level, centre line |
| ORRA-0210_OrchardStake | primary | 0.9 x 0.19 x 1.96 | one-off | 2,948 | 3 | where the tree stem stands, at ground level |
| ORRA-0211_LogFlume | primary | 3.12 x 0.98 x 1.35 | 3 x 0 x -0.06 | 3,442 | 3 | start of the channel, ground level below its centre line |
| ORRA-0212_WateringTrough | primary | 2.51 x 1.38 x 1.26 | one-off | 7,857 | 2 | centre of the trough at ground level |
| ORRA-0213_PaleOrchardFence | primary | 2.05 x 0.11 x 1.38 | 2 x 0 x 0 | 8,724 | 1 | start of the fence line at ground level |
| ORRA-0214_WattleFence | primary | 2.08 x 0.08 x 1.43 | 2 x 0 x 0 | 26,056 | 1 | start of the fence line at ground level |
| ORRA-0215_FieldGatePosts | primary | 4.42 x 0.19 x 2.02 | one-off | 1,704 | 2 | centre of the hinge post at ground level |
| ORRA-0216_SeedlingGreenhouse | primary | 3.5 x 2.04 x 2.33 | one-off | 37,890 | 9 | centre of the floor at ground level; the door is on +X |
| ORRA-0217_CompostBin | primary | 1.25 x 1.95 x 1.45 | 1.2 x 0 x 0 | 9,184 | 1 | centre of the bin at ground level; the open front faces -Y (Unreal: +Y) |
| ORRA-0218_ToolShelter | primary | 2.66 x 1.59 x 2.48 | one-off | 18,674 | 4 | centre of the floor at ground level; open side faces -Y (Unreal: +Y) |
| ORRA-0219_FruitBasket | primary | 0.51 x 0.46 x 0.36 | one-off | 25,679 | 1 | centre of the base at ground level |
| ORRA-0220_StackedHayBales | primary | 2.3 x 1.74 x 1.2 | one-off | 32,616 | 3 | centre of the base at ground level |
| ORRA-0211_LogFlume_Water | companion | 3.12 x 0.22 x 0.07 | 3 x 0 x -0.06 | 468 | 0 | same as ORRA-0211_LogFlume |
| ORRA-0215_FieldGateLeaf | companion | 2.83 x 0.09 x 1.17 | one-off | 3,690 | 1 | hinge line at ground level; the leaf runs along +X |
| ORRA-0220_HayBaleSingle | companion | 1.02 x 0.56 x 0.45 | one-off | 4,916 | 1 | centre of the base at ground level |
| ORRA-0261_WroughtStreetLamp | primary | 0.52 x 0.94 x 3.44 | one-off | 14,852 | 2 | centre of the base at ground level |
| ORRA-0262_CourtyardBollardLight | primary | 0.42 x 0.42 x 1.05 | one-off | 2,328 | 1 | centre of the base at ground level |
| ORRA-0263_SuspendedLantern | primary | 0.16 x 0.19 x 0.63 | one-off | 5,200 | 1 | fixing point of the hook, the lantern hangs below it |
| ORRA-0264_GlassPendantLamp | primary | 0.33 x 0.33 x 1.16 | one-off | 5,492 | 1 | ceiling plate, the lamp hangs below it |
| ORRA-0265_OilTableLantern | primary | 0.16 x 0.17 x 0.35 | one-off | 4,084 | 1 | centre of the base |
| ORRA-0266_ShieldWallSconce | primary | 0.23 x 0.21 x 0.56 | one-off | 3,126 | 1 | wall plane at the height of the arm; the lamp faces -Y (Unreal: +Y) |
| ORRA-0267_WindowCandleHolder | primary | 0.24 x 0.16 x 0.16 | one-off | 2,172 | 1 | centre of the dish |
| ORRA-0268_PublicTimberBench | primary | 1.87 x 0.6 x 0.87 | one-off | 7,756 | 2 | centre of the bench at ground level; people look towards -Y (Unreal: +Y) |
| ORRA-0269_CurvedStoneBench | primary | 2.94 x 0.95 x 0.52 | one-off | 6,228 | 4 | middle of the seat arc at ground level; the centre of the circle is 1.86 m along +Y |
| ORRA-0270_CoveredWaitingBench | primary | 3.18 x 1.98 x 2.72 | one-off | 21,726 | 5 | centre of the shelter at ground level; open side faces -Y (Unreal: +Y) |
| ORRA-0271_CourtyardPicnicTable | primary | 1.91 x 1.72 x 0.78 | one-off | 5,452 | 5 | centre of the base at ground level |
| ORRA-0272_DrinkingCupStand | primary | 0.63 x 0.6 x 1.35 | one-off | 10,196 | 3 | centre of the base at ground level; people stand on the -Y side (Unreal: +Y) |
| ORRA-0273_LowStonePlanter | primary | 1.32 x 0.62 x 0.81 | one-off | 16,384 | 1 | centre of the base at ground level |
| ORRA-0274_TallGlazedPlanter | primary | 0.66 x 0.65 x 1.38 | one-off | 14,369 | 1 | centre of the base at ground level |
| ORRA-0275_CityNoticeboard | primary | 1.98 x 1.13 x 2.79 | one-off | 9,576 | 4 | centre between the posts at ground level; the board faces -Y (Unreal: +Y) |
| ORRA-0276_DirectionalSignpost | primary | 1.6 x 1.47 x 3.05 | one-off | 5,764 | 2 | centre of the base at ground level |
| ORRA-0277_RopeClothesline | primary | 4.26 x 1.04 x 2.62 | 4 x 0 x 0 | 25,860 | 2 | first post at ground level, line runs along +X |
| ORRA-0278_CourtyardShadeCanopy | primary | 4.93 x 4.93 x 3.6 | one-off | 17,318 | 4 | centre of the shaded area at ground level |
| ORRA-0279_OutdoorDryingRack | primary | 2.2 x 1.1 x 1.96 | one-off | 74,573 | 1 | centre of the base at ground level |
| ORRA-0280_ShiftBellHousing | primary | 1.39 x 1.06 x 3.08 | one-off | 15,432 | 4 | centre of the base at ground level; the bell sign faces -Y (Unreal: +Y) |
| ORRA-0277_RopeClothesline_Empty | companion | 4.27 x 1.04 x 2.62 | 4 x 0 x 0 | 7,220 | 2 | first post at ground level, line runs along +X |
| ORRA-0280_ShiftBell | companion | 0.62 x 0.51 x 1.09 | one-off | 6,422 | 1 | axle of the bell; it swings round local X |

### Notes per asset

* **ORRA-0201_TimberVegetableBed**: 2.4 x 1.2 m, 0.43 m high, nailed boards on stakes. Three rows: cabbage, carrots, red-stalked chard. Beds can stand end to end. Path width between beds: 0.8 m.
* **ORRA-0202_StoneHerbBed**: Oval bed, 2.3 x 1.5 m, 0.49 m high, three courses and a flat rim that serves as a seat. Sage, spiked purple herb, needle herb, chives and creeping thyme.
* **ORRA-0203_FurrowedField**: Ploughed ground, 4 x 3.6 m, repeats in both directions. Six ridges 0.6 m apart, tops about +0.09 m, furrows -0.09 m. The crop rows 0205, 0206 and 0207 stand on the `ridge` points. No collision: use the landscape below it.
* **ORRA-0204_StubbleField**: Field after harvest, 3 x 3 m, repeats in both directions. Rows of cut stalks 7 to 15 cm high along X, loose straw between them. No collision.
* **ORRA-0205_MatureGrainRow**: Ripe grain, one 2 m row along X, about 1 m high with nodding ears. Set rows 0.2 to 0.3 m apart for a closed field, or one per ridge of 0203. No collision.
* **ORRA-0206_YoungGrainRow**: Young grain, one 2 m row along X, up to 0.3 m high. Use the same spacing as the ripe row, so a field can change over time.
* **ORRA-0207_LeafyVegetableRow**: Eight planting spots in a 2 m row, 0.25 m apart: three cabbages, three lettuces and two groups of leeks. Fits the ridges of 0203 and the beds.
* **ORRA-0208_BeanTrellis**: A-frame of twelve bark poles, 2.1 m high, 2 m module along X. Climbing beans with pods and small red flowers. Blocks the player.
* **ORRA-0209_BerryCaneRow**: Tied berry canes between two posts, 2.4 m module along X, 1.5 m high. Rows 1.6 m apart leave room to pick. Blocks the player.
* **ORRA-0210_OrchardStake**: Two posts, two cross bars and a figure-of-eight rope tie for a young tree with a stem of up to 6 cm (ORRA-0163). 1.56 m high, posts reach 0.4 m into the ground.
* **ORRA-0211_LogFlume**: Hollowed log on crossed poles, 3 m long, falls 6 cm along +X (1:50). Place the next one at (3, 0, -0.06): the ends overlap by 12 cm. Water comes as a separate mesh.
* **ORRA-0212_WateringTrough**: Stone trough for filling watering cans, 1.7 x 0.66 x 0.56 m, with an iron-cramped rim, a tap post behind it and a copper can in front. The water surface is its own material slot.
* **ORRA-0213_PaleOrchardFence**: Cleft pales twisted into wire, 2 m module along X, 0.9 m high. It carries the post at its start and one in the middle: the next module or a gate post closes the end. Follows gentle curves and slopes.
* **ORRA-0214_WattleFence**: Hurdle woven from willow rods round nine stakes, 2 m module along X, 1.1 m high. Every rod is modelled. Rod ends stick out about 2 cm, so neighbours mesh. Keep it upright on slopes and step it.
* **ORRA-0215_FieldGatePosts**: Two braced oak posts, 3.1 m apart (centres), clear width 2.9 m: a hand cart passes. The swinging leaf is a separate mesh; put it on the `hinge` point.
* **ORRA-0216_SeedlingGreenhouse**: Small glasshouse, 2.6 x 1.9 m, ridge 2.3 m. Low stone wall, painted frame, overlapping panes, eight seed trays inside. Door stands open, clear width 0.8 m; headroom inside is 1.6 m at the walls and 2.2 m in the middle. Glass is its own material slot.
* **ORRA-0217_CompostBin**: Slatted compost bin, 1.25 m square, 1 m high. The front boards slide in two grooves; three are in, one lies on the ground. Set several side by side every 1.2 m.
* **ORRA-0218_ToolShelter**: Open lean-to, 2.3 x 1.05 m, front 2.2 m high. Shake roof, six tools leaning on the back rail: spade, fork, wooden rake, hoe, scythe, broom, and a bucket. Needs a wall or hedge behind it only for looks.
* **ORRA-0219_FruitBasket**: Woven willow basket, 0.46 m wide, 0.25 m high, with 37 picked fruits. Every rod is modelled. Matches the fruit of the orchard tree 0166.
* **ORRA-0220_StackedHayBales**: Six straw bales (0.92 x 0.46 x 0.37 m each) in three layers, 1.1 m high, loose straw on the ground. Steps of 0.37 m: climbable. A single bale comes as a companion.
* **ORRA-0211_LogFlume_Water**: Water ribbon for the log channel. Same position and rotation. Flow runs along +X.
* **ORRA-0215_FieldGateLeaf**: Five-bar gate leaf, 2.8 m long, strap hinges at 0.38 and 1.12 m. Turns round local Z. Opens to either side by up to 100 degrees; the latch arm rests on the hook of the far post.
* **ORRA-0220_HayBaleSingle**: Single bale for steps, seats and carts.
* **ORRA-0261_WroughtStreetLamp**: Four forged bars bound together, scrolled feet on a stone base, 3.4 m high. The lantern hangs 0.5 m in front of the post, its underside at 2.74 m. `light` marks the place for the point light. Flame is its own emissive slot.
* **ORRA-0262_CourtyardBollardLight**: Knee-high lamp for courtyards and garden paths, 0.99 m high, 0.42 m base. Eight-sided stone post, caged glass, copper hood that throws the light down. Space 3 to 4 m.
* **ORRA-0263_SuspendedLantern**: Four-sided hand lantern on a hook and chain, 0.63 m from hook to underside. For porches, stalls and boats. The chain can be scaled in Z as a whole asset up to 1.2 without visible stretching.
* **ORRA-0264_GlassPendantLamp**: Blown glass globe, 0.34 m wide, on a twisted cord, 1.17 m from ceiling to underside. Hang it with the underside at 2.0 m or higher where people walk. Glass has its own slot; use a cheap translucent material.
* **ORRA-0265_OilTableLantern**: Oil lantern for tables, sills and hands, 0.35 m to the top of the handle. Brass tank, wick knob, glass chimney in a wire guard. `light` marks the flame.
* **ORRA-0266_ShieldWallSconce**: Candle on a forged arm in front of a hammered copper shield that reflects the light and keeps soot off the wall. 0.55 m high, sticks out 0.21 m. Fix the pivot at 1.6 to 1.8 m.
* **ORRA-0267_WindowCandleHolder**: Iron chamber candlestick with a finger ring, 0.16 m high with the flame, and a small brass snuffer beside it. Fits window sills from 0.17 m depth.
* **ORRA-0268_PublicTimberBench**: Seven timber slats on two double-bar iron frames with scrolls, 1.86 m wide, seat height 0.44 m, back 0.86 m. Seats three.
* **ORRA-0269_CurvedStoneBench**: Quarter circle of stone seat, radius 1.86 m on its centre line, 0.48 m deep, 0.455 m high. Four of them turned round `ring_centre` close a ring round a tree (ORRA-0167) or a well; use two or three to leave a way in.
* **ORRA-0270_CoveredWaitingBench**: Three-sided shelter with a bench for four, 2.7 x 1.2 m between the posts, front edge of the roof 2.4 m high, headroom 2.2 m. Blue boarding, shake roof, one lantern. The wave plate on the right post is a neutral picture for a ferry or cart stop; it carries no story meaning.
* **ORRA-0271_CourtyardPicnicTable**: Table with fixed benches for six, 1.9 x 1.72 m, top 0.755 m, seats 0.46 m high. Bolted trestles; the legs are straight-cut, so stand it on level paving.
* **ORRA-0272_DrinkingCupStand**: Public water stand, 1.29 m high. Stone bowl at 0.87 m, copper spout with a tap, two cups on chains and one left on the rim. Water is its own slot.
* **ORRA-0273_LowStonePlanter**: Stone trough on two feet, 1.32 x 0.53 m, 0.46 m high, with a carved double-wave band. Two flower tufts, three low shrubs and creepers over the rim. The plants are part of the mesh.
* **ORRA-0274_TallGlazedPlanter**: Glazed jar, 0.88 m high, 0.54 m wide, planted to about 1.4 m. Slate-blue running glaze over a ribbed belly. Stands in pairs at doors and gates.
* **ORRA-0275_CityNoticeboard**: Roofed board for public notices, 1.9 m wide over the roof, 2.4 m high, writing area 1.45 x 1.0 m. Eight pinned sheets from one 2 x 2 atlas: the marks are pen strokes without readable text. Replace the PAPER texture to show real notices.
* **ORRA-0276_DirectionalSignpost**: Four pointed boards on an oak post, 3.0 m high, lowest board at 1.86 m. Each board carries a raised picture on both sides (water, garden, food, houses) and three plain bars instead of words, so no language or place name is fixed. Boards are part of the mesh; turn the whole post.
* **ORRA-0277_RopeClothesline**: Two T-posts 4 m apart with three ropes, seven cloths and wooden pegs, 2.1 m high. The cloths are baked in and do not move; they have no collision, so people walk through. An empty line comes as a companion.
* **ORRA-0278_CourtyardShadeCanopy**: Saddle-shaped sailcloth on four leaning poles, 3.3 x 3.3 m, high corners 2.95 m, low corners 2.3 m, middle about 2.6 m. Guy ropes reach 1.1 m beyond the poles; keep those strips clear of paths. Cloth and ropes have no collision.
* **ORRA-0279_OutdoorDryingRack**: Lashed pole frame for drying food and herbs outdoors, 2.2 x 1.1 m, 1.95 m high, with 24 herb bundles and three strings of onions. Different use and shape from the net rack of the harbor kit (ORRA-0097).
* **ORRA-0280_ShiftBellHousing**: Open belfry on a stone pier, 3.1 m high, for shift changes and warnings. The bell with its yoke, wheel arm and rope is a separate mesh for swinging; place it on `bell_axle`. A bell was chosen instead of a clock because the day length and time system of Bellmouth are not in the brief.
* **ORRA-0277_RopeClothesline_Empty**: Companion of ORRA-0277 without washing, for posts where the cloths should be separate simulated actors.
* **ORRA-0280_ShiftBell**: Bronze-coloured bell, 0.36 m wide, with yoke, clapper, lever arm and pull rope. Swings up to 25 degrees round X without touching the posts. The rope is stiff; swap it for a cable component if it should move on its own.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 28 passed clean, 17 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0208_BeanTrellis: texel_density: M_BM_RopeFibre: 3.83x the density its 0.125 m tile implies
* ORRA-0209_BerryCaneRow: pivot: origin is 0.059 m outside the bounds
* ORRA-0209_BerryCaneRow: uv_area: 432 of 20956 triangles (2.06%) have no UV area
* ORRA-0209_BerryCaneRow: normals: 0 zero-length/non-finite, 1.53% of corners oppose their face
* ORRA-0210_OrchardStake: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-0211_LogFlume: texel_density: M_BM_RopeFibre: 2.57x the density its 0.125 m tile implies
* ORRA-0218_ToolShelter: texel_density: M_BM_RopeFibre: 4.24x the density its 0.125 m tile implies
* ORRA-0219_FruitBasket: uv_area: 148 of 25679 triangles (0.58%) have no UV area
* ORRA-0220_StackedHayBales: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-0211_LogFlume_Water: pivot: origin is 0.786 m outside the bounds
* ORRA-0215_FieldGateLeaf: pivot: origin is 0.070 m outside the bounds
* ORRA-0220_HayBaleSingle: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-0264_GlassPendantLamp: texel_density: M_BM_RopeFibre: 3.54x the density its 0.125 m tile implies
* ORRA-0275_CityNoticeboard: texel_density: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies
* ORRA-0277_RopeClothesline: texel_density: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies
* ORRA-0278_CourtyardShadeCanopy: texel_density: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies
* ORRA-0279_OutdoorDryingRack: texel_density: M_BM_RopeFibre: 3.15x the density its 0.125 m tile implies
* ORRA-0277_RopeClothesline_Empty: texel_density: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies
* ORRA-0280_ShiftBell: texel_density: M_BM_RopeFibre: 2.41x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal. Leaf cost, lamp brightness and collision feel are untested.
* `ORRA-0205_MatureGrainRow` and `ORRA-0207_LeafyVegetableRow` are single rows. A whole field needs many instances: use instanced meshes and thin them out beyond 25 m.
* The grain, vegetables and berries have no wind weights beyond the standard second UV set of the foliage kit. The wind recipe is the one of Batch_007.
* The glass of `ORRA-0216_SeedlingGreenhouse` and of the lamps is a plain glass material slot without textures, because clear glass has nothing to paint. How to set it up in Unreal is in `UNREAL_IMPORT.md`, section 4c.
* The greenhouse can be entered through the open door, but its door has no moving part of its own.
* The canopy (0278) and the laundry (0277) are still cloth, not simulated.
* The pool of light from a lamp is not baked in. Without a point light the glass glows but lights nothing.
* Lamps and lanterns are close relatives of `ORRA-0255` and `ORRA-0256` in Batch_010. They were drawn differently on purpose; the catalog asks for both.
* The bell (0280) makes no sound and its swing is not animated.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the hinge parts of `0215_FieldGateLeaf`, the three tools in `0218_ToolShelter` (32 to 139 mm in front of the wall), the scroll of `0261_WroughtStreetLamp`, the scroll of `0266_ShieldWallSconce` (it lies on its arm), the feet of `0268_PublicTimberBench`, the seat back of `0270_CoveredWaitingBench`, the roof of `0275_CityNoticeboard`, the arm of `0276_DirectionalSignpost` and the copper roof of `0280_ShiftBellHousing` (45 mm). The wires of `0213_PaleOrchardFence` lie on the pales, and the open door of `0216_SeedlingGreenhouse` hangs on two strap hinges (it stood 21 mm beside its post without any). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0215_FieldGateLeaf` 6 mm shorter, `0261_WroughtStreetLamp` 15 mm less deep, `0276_DirectionalSignpost` 5 mm shorter, `0280_ShiftBellHousing` 50 mm lower.
