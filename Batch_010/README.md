# Batch_010 - Water, energy, town utilities, kitchen and bakery

Forty families in two groups: rows 0241 to 0260 bring water, wind and light through the town, rows 0281 to 0300 fill a kitchen, a bakery and a dining room.
Four companion meshes come with them: the pump lever, the gutter outlet and the two wind rotors.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). Pivot = centre at floor or ground level. Wall pieces = wall plane. Small kitchen pieces stand on z = 0, so their pivot goes on the table top.
* **The pipe kit has one flange size**: 0247 (2 m), 0248 (bend), 0249 (valve), and the pipe ends of 0246, 0253 and 0260 fit together. Pipe pivot = centre of the start flange;
  set it 0.21 m above the ground and the clip feet touch the ground.
* **Sun and wind come from +X.** The glass of 0254 and the rotor of 0253 face +X. Do not turn them away from it.
* **Moving parts are separate** (pump lever, both rotors). The manifest gives the point and the axis under `connections`; the notes give a sensible speed.
* Outdoor copper is green (`M_BM_HarborCopperPatina`), kitchen copper is scrubbed (`M_BM_KitchenCopper`). Outdoor timber is grey-brown, kitchen timber is oiled. Do not swap them.
* All heights are usable heights: hob 0.88 m, counters 0.90 m, basin rim 0.88 m, table 0.76 m, oven floor 0.97 m.

## What goes together

| Use | Pieces |
|---|---|
| Square or street corner | 0241, 0242 with lever, 0243, 0255, 0257, 0258 |
| Water supply | 0245, 0246, 0247 to 0249, 0260; drain 0259 |
| Behind a house | 0244, 0250, 0251 with outlet, 0252 with sails, 0254, 0256 |
| Edge of town, windy ground | 0253 with sails |
| House kitchen | 0281, 0283, 0285, 0289 to 0297, 0298, 0300 |
| Bakery | 0282, 0284, 0286, 0287, 0288 |
| Dining room | 0299 with 0293, 0294, 0295, 0296 on it |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0241_PublicFountain | primary | 1.7 x 1.24 x 2.18 | one-off | 11,996 | 4 | centre of the base at ground level |
| ORRA-0242_HandPump | primary | 1.06 x 1.35 x 1.67 | one-off | 7,850 | 2 | centre of the pump case at ground level; the spout is on -Y (Unreal: +Y) |
| ORRA-0243_CoveredWell | primary | 2.24 x 1.82 x 2.79 | one-off | 25,586 | 12 | centre of the base at ground level |
| ORRA-0244_CeramicWaterJar | primary | 0.69 x 0.75 x 1.28 | one-off | 11,176 | 1 | centre of the base at ground level |
| ORRA-0245_CisternHouse | primary | 3.5 x 3.08 x 2.53 | one-off | 41,080 | 3 | centre of the building at ground level; hatch and tap are on -Y (Unreal: +Y) |
| ORRA-0246_TimberWaterTower | primary | 3.07 x 2.84 x 6.14 | one-off | 34,572 | 8 | centre of the base at ground level |
| ORRA-0247_CopperPipe_Straight2m | primary | 2 x 0.2 x 0.31 | 2 x 0 x 0 | 4,388 | 1 | centre of the start flange; the pipe runs along +X |
| ORRA-0248_CopperPipe_Elbow90 | primary | 0.4 x 0.4 x 0.31 | 0.3 x 0.3 x 0 | 3,816 | 1 | centre of the start flange |
| ORRA-0249_PipeValve | primary | 0.4 x 0.34 x 0.83 | 0.4 x 0 x 0 | 5,720 | 3 | centre of the start flange |
| ORRA-0250_RainBarrel | primary | 0.95 x 0.85 x 2.08 | one-off | 7,920 | 2 | centre of the barrel at ground level; the wall is behind it at y = 0.42 |
| ORRA-0251_RoofGutter_2m | primary | 2 x 0.21 x 0.17 | 2 x 0 x 0 | 3,338 | 0 | centre of the rim at the start; the eaves board is behind it at y = 0.13 |
| ORRA-0252_WallRotorBracket | primary | 0.92 x 0.62 x 1.49 | one-off | 3,616 | 1 | wall plane at the height of the shaft; the rotor side is -Y (Unreal: +Y) |
| ORRA-0253_WindHouse | primary | 3.04 x 2.81 x 6.12 | one-off | 33,304 | 3 | centre of the hut at ground level; the door is on -Y, the wind comes from +X |
| ORRA-0254_SolarWaterFrame | primary | 1.23 x 2.25 x 1.78 | one-off | 5,000 | 2 | centre between the feet at ground level; the glass faces +X, towards the sun |
| ORRA-0255_LampPostFluted | primary | 0.46 x 0.65 x 3.35 | one-off | 4,704 | 3 | centre of the base at ground level |
| ORRA-0256_HoodedWallLantern | primary | 0.31 x 0.48 x 0.54 | one-off | 5,296 | 1 | wall plane at the height of the hood rim; the lamp faces -Y (Unreal: +Y) |
| ORRA-0257_UtilityCabinet | primary | 1.26 x 0.64 x 1.83 | one-off | 10,316 | 1 | centre at ground level; the doors are on -Y (Unreal: +Y) |
| ORRA-0258_SlattedWasteBin | primary | 0.63 x 0.62 x 1.22 | one-off | 9,580 | 1 | centre of the base at ground level |
| ORRA-0259_StormDrainOutlet | primary | 2.71 x 2.75 x 1.84 | one-off | 18,876 | 9 | centre of the wall face at the apron floor; water leaves towards -Y (Unreal: +Y) |
| ORRA-0260_WaterTreatmentShed | primary | 4.68 x 5.28 x 3.75 | one-off | 47,762 | 5 | centre of the shed at ground level; the door is on -Y (Unreal: +Y), the open settling tank behind it on +Y |
| ORRA-0242_HandPump_Lever | companion | 0.11 x 0.7 x 0.83 | one-off | 648 | 0 | fulcrum; the lever turns round local X |
| ORRA-0251_RoofGutter_Outlet | companion | 0.3 x 0.2 x 1.06 | one-off | 2,360 | 0 | centre of the rim at the start, same as the gutter |
| ORRA-0252_WallRotor_Sails | companion | 1.96 x 0.56 x 1.99 | one-off | 17,168 | 0 | centre of the hub; it turns round local Y, front faces -Y (Unreal: +Y) |
| ORRA-0253_WindHouse_Sails | companion | 0.52 x 3.1 x 3.1 | one-off | 22,792 | 0 | centre of the hub; it turns round local X, front faces +X |
| ORRA-0281_CastIronRange | primary | 1.5 x 0.89 x 2.21 | one-off | 14,986 | 3 | centre at floor level; the doors are on -Y (Unreal: +Y), the back stands 0.40 m behind the pivot |
| ORRA-0282_BreadOven | primary | 2.01 x 2 x 2.15 | one-off | 18,826 | 4 | centre of the base at ground level; the mouth is on -Y (Unreal: +Y) |
| ORRA-0283_TiledHearthSurround | primary | 1.84 x 0.83 x 1.27 | one-off | 9,728 | 5 | wall plane at floor level, middle of the opening; it faces -Y (Unreal: +Y) |
| ORRA-0284_BakerPrepCounter | primary | 1.9 x 0.74 x 1.05 | one-off | 10,734 | 3 | centre at floor level; the drawers are on -Y (Unreal: +Y) |
| ORRA-0285_StoneWorktop | primary | 1.8 x 0.66 x 1.06 | one-off | 15,740 | 6 | centre at floor level; it opens to -Y (Unreal: +Y), the splash edge is on +Y |
| ORRA-0286_KneadingBoard | primary | 0.72 x 0.5 x 0.13 | one-off | 4,064 | 2 | centre; it rests on the table at z = 0, the front lip hangs over the edge on -Y |
| ORRA-0287_RollingPin | primary | 0.45 x 0.07 x 0.07 | one-off | 1,744 | 1 | centre of the resting line; the pin lies along X |
| ORRA-0288_BreadLoafStack | primary | 0.6 x 0.43 x 0.24 | one-off | 13,180 | 3 | centre of the base at ground level |
| ORRA-0289_CookwareWallRack | primary | 1.13 x 0.3 x 0.78 | one-off | 8,888 | 1 | wall plane at the height of the front rail; it faces -Y (Unreal: +Y) |
| ORRA-0290_CastPotLidded | primary | 0.34 x 0.28 x 0.25 | one-off | 4,880 | 2 | centre of the base at ground level |
| ORRA-0291_CopperKettle | primary | 0.31 x 0.22 x 0.28 | one-off | 4,456 | 3 | centre of the bottom; the spout points to +X |
| ORRA-0292_StoneMortar | primary | 0.28 x 0.24 x 0.23 | one-off | 2,696 | 1 | centre of the base at ground level |
| ORRA-0293_MixingBowl | primary | 0.41 x 0.34 x 0.19 | one-off | 4,160 | 1 | centre of the base at ground level |
| ORRA-0294_ServingPlate | primary | 0.3 x 0.3 x 0.03 | one-off | 3,840 | 1 | centre of the base at ground level |
| ORRA-0295_ServingSpoon | primary | 0.29 x 0.06 x 0.03 | one-off | 2,202 | 2 | end of the handle, resting on the table; the spoon points to +X |
| ORRA-0296_CuttingBoard | primary | 0.57 x 0.26 x 0.08 | one-off | 2,814 | 2 | centre of the board, resting on the table; the handle is on +X |
| ORRA-0297_PantryCabinet | primary | 1.3 x 0.57 x 2.03 | one-off | 18,872 | 1 | centre at floor level; the doors are on -Y (Unreal: +Y) |
| ORRA-0298_SpiceRack | primary | 0.68 x 0.11 x 0.61 | one-off | 11,512 | 1 | wall plane, middle of the lower edge; it faces -Y (Unreal: +Y) |
| ORRA-0299_CommunalTable | primary | 2.6 x 0.92 x 0.76 | one-off | 6,956 | 4 | centre of the base at ground level |
| ORRA-0300_StoneWashBasin | primary | 1.02 x 0.61 x 1.21 | one-off | 9,752 | 7 | centre at floor level; the back board on +Y stands 0.30 m behind the pivot, against the wall |

### Notes per asset

* **ORRA-0241_PublicFountain**: Four-sided stone pillar with two spouts, 2.1 m high. Bowl at 0.84 m on the -Y side, a low one at 0.52 m on the +Y side for children and animals. Water is its own slot.
* **ORRA-0242_HandPump**: Boarded pump case with copper cap, iron spout at 0.69 m and a drain grate for a bucket, 1.6 m high. The lever is a separate mesh so it can move; put it on `lever`.
* **ORRA-0243_CoveredWell**: Round stone well under a shake roof, 2.8 m high, curb 0.84 m. Windlass with crank, rope and bucket. The water stands 0.24 m above the ground inside the curb, so no hole in the landscape is needed; the dark lining hides the depth. The windlass is fixed.
* **ORRA-0244_CeramicWaterJar**: Coil-built water jar with lid, tap and iron tripod, 1.28 m high, about 150 litres. A clay cup stands under the tap.
* **ORRA-0245_CisternHouse**: Closed stone tank house, 3.4 x 2.7 m, 2.6 m high: slab roof, vents in both gables, hatch (closed), rungs, valve and draw-off trough. Not enterable. Different from the open basin ORRA-0145.
* **ORRA-0246_TimberWaterTower**: Coopered tank for about 6 cubic metres on a braced trestle, 6.1 m to the tip, 2.8 m wide. A person can walk between the legs (clear height 1.9 m under the lower braces at the sides, 2.9 m in the middle). The ladder has no climbing volume.
* **ORRA-0247_CopperPipe_Straight2m**: Copper main, 11 cm thick, 2 m module with bolted iron flanges. Two clip feet carry it 0.21 m above the ground (put the pivot at z = 0.21) or, turned 90 degrees round X, on a wall. Flange faces meet at the module ends.
* **ORRA-0248_CopperPipe_Elbow90**: Quarter bend for the 11 cm main, radius 0.25 m: leaves at (0.30, 0.30) towards +Y. Turn it round X for risers. Fits ORRA-0247, 0249, 0245 and 0260.
* **ORRA-0249_PipeValve**: Gate valve for the 11 cm main, 0.4 m long, handwheel 0.55 m above the pipe, stone saddle below. The wheel is part of the mesh.
* **ORRA-0250_RainBarrel**: Oak barrel for about 250 litres on a stone and board stand, half lid, brass tap at 0.43 m, overflow pipe. The downpipe piece ends at 2.05 m and meets the outlet of ORRA-0251 or a gutter.
* **ORRA-0251_RoofGutter_2m**: Half-round copper gutter, 13 cm wide, 2 m module with three iron brackets. It collects roof water for the barrel ORRA-0250. No collision, it hangs at eaves height.
* **ORRA-0252_WallRotorBracket**: Wall bracket and gear box of a small wind drive, 0.9 m wide, 1.5 m high, sticks out 0.46 m. A push rod comes out below for a pump, bellows or hoist. The rotor is a separate mesh; put it on `rotor`. Mount it 3.2 m or higher.
* **ORRA-0253_WindHouse**: Stone and board hut, 2.1 m square, with a braced mast, 5.7 m to the shaft. It drives a pump or a small generator; the catalog leaves that open and so does the model. Door closed, not enterable. The rotor is separate; put it on `rotor`. The tail vane shows the wind from +X.
* **ORRA-0254_SolarWaterFrame**: Water heater: copper pipes on a black plate behind glass, 1.9 x 1.25 m, set 12 degrees off vertical because the sun of Bellmouth never leaves the horizon. Turn +X to the sun. It makes warm water, not electricity.
* **ORRA-0255_LampPostFluted**: Fluted cast post with a square lantern on top, 3.3 m high, with a bar for the lamplighter's ladder. Plain street version; the forged ORRA-0261 is the richer one for squares. Space 14 to 18 m.
* **ORRA-0256_HoodedWallLantern**: Lantern under a barrel-shaped copper hood that keeps rain off and light out of upper windows. 0.54 m high, sticks out 0.48 m. Fix the pivot at 2.4 to 2.8 m.
* **ORRA-0257_UtilityCabinet**: Painted cabinet for street valves and lamp gas or cable ends, 1.1 m wide, 1.75 m high, with louvred doors and a copper lid. Doors are closed and fixed.
* **ORRA-0258_SlattedWasteBin**: Slatted litter bin with a copper hood against rain, 1.13 m high, a little cloth and paper scrap inside.
* **ORRA-0259_StormDrainOutlet**: Headwall for a storm drain, 2.7 m wide, 1.7 m high, with a 0.8 m pipe behind bars, stepped wing walls and a paved apron. The bank goes over and behind it; the pipe reaches 1.35 m into the bank and is closed at its end. The trickle of water is its own slot.
* **ORRA-0260_WaterTreatmentShed**: Shed for cleaning drinking water, 4.6 x 3.4 m, 3.7 m high with ridge vent, plus an open settling tank with paddle wheel behind it. Door and window are closed and dark, the shed is not enterable. A 11 cm pipe flange on +X fits the pipe kit 0247 to 0249.
* **ORRA-0242_HandPump_Lever**: Lever of ORRA-0242. Rest position as built; one stroke turns it from 0 to -55 degrees round X (grip moves up). No collision, so it cannot push the player.
* **ORRA-0251_RoofGutter_Outlet**: Closed end of the gutter with a funnel and 0.9 m of downpipe.
* **ORRA-0252_WallRotor_Sails**: Six cloth sails on ash arms, 2 m across. Rotor for ORRA-0252. About 25 turns a minute in a fresh wind looks right.
* **ORRA-0253_WindHouse_Sails**: Eight striped sails, 3.1 m across. Rotor for ORRA-0253. 12 to 18 turns a minute. Blade tips stay 4.1 m above the ground.
* **ORRA-0281_CastIronRange**: Household range, 1.46 m wide, hob at 0.88 m, stove pipe up to 2.18 m. Fire box, ash door with draught wheel, oven and warming oven; all doors are closed and fixed. A cloth hangs on the brass rail.
* **ORRA-0282_BreadOven**: Wood-fired oven, 2.0 x 2.0 m, baking floor at 0.97 m, chimney 2.2 m. Stone base with a log store, brick front, plastered dome. The iron door leans beside the mouth. Works in a bakery room or a yard under a roof. The mouth is 0.62 m deep and closed behind.
* **ORRA-0283_TiledHearthSurround**: Tiled fireplace front, 1.84 m wide, mantel shelf at 1.23 m, fire opening 0.92 x 0.74 m. Every tile is modelled; the border tiles carry a raised wave. Fire dogs and unlit logs included. It stands in front of the wall, no hole needed; the flue is not modelled.
* **ORRA-0284_BakerPrepCounter**: Baker's bench, 1.9 x 0.74 m, top at 0.90 m, three drawers (closed), shelf with a flour sack, a dough crock and two jars. Free space on top for the loose kitchen pieces of this batch.
* **ORRA-0285_StoneWorktop**: Stone slab on three brick piers, 1.8 x 0.66 m, top at 0.90 m, two open bays with a board shelf. Bowls and a basket of roots stand on the shelf.
* **ORRA-0286_KneadingBoard**: Board of 72 x 50 cm with a stop rail behind and a lip that grips the table edge, flour and a ball of dough on it. Put it with the front edge flush to the edge of a table.
* **ORRA-0287_RollingPin**: Turned beech pin, 45 cm long, 6.6 cm thick.
* **ORRA-0288_BreadLoafStack**: Six long loaves on a slatted board and one round loaf in front, 26 cm high. All seven are shaped separately.
* **ORRA-0289_CookwareWallRack**: Forged wall rail, 1.1 m wide, with an iron pan, two copper pans and three ladles on hooks. Rail at 1.75 m above the floor looks right.
* **ORRA-0290_CastPotLidded**: Cast pot with lid on three short feet, 33 cm wide over the handles, 25 cm high, about 7 litres. The lid is part of the mesh.
* **ORRA-0291_CopperKettle**: Copper kettle with a swan-neck spout, wooden grip and brass bail, 27 cm high with the handle up, about 2.5 litres. The copper is scrubbed, not green like the outdoor copper.
* **ORRA-0292_StoneMortar**: Stone mortar with four rim lugs, 18 cm wide, pestle leaning in ground spice, a few seeds beside it. 23 cm high with the pestle.
* **ORRA-0293_MixingBowl**: Stoneware bowl, 34 cm across, pouring lip on -Y, two raised blue-green lines and a wooden spoon in it. About 5 litres.
* **ORRA-0294_ServingPlate**: Serving plate, 30 cm across, cream glaze with a raised wave on the rim. Plates of this model stack every 1.2 cm.
* **ORRA-0295_ServingSpoon**: Carved wooden spoon, 29 cm long, three carved lines at the handle end.
* **ORRA-0296_CuttingBoard**: Board of 42 x 26 cm with a ring handle, a kitchen knife and a sliced root on it.
* **ORRA-0297_PantryCabinet**: Painted food cupboard, 1.2 x 0.52 m, 2.03 m high. Slatted upper doors let air in and show jars, cheeses and bottles behind; the lower doors are solid. All doors are closed and fixed.
* **ORRA-0298_SpiceRack**: Wall shelf for 20 jars, 68 x 61 cm, 10.5 cm deep, brass rail in front of every row. Glass and glazed jars; the filling uses existing materials. Hang it 1.2 to 1.4 m above the floor.
* **ORRA-0299_CommunalTable**: Table for eight to ten, 2.6 x 0.92 m, top at 0.76 m, on two turned trestles with a wedged stretcher. Knee room between the trestles is 1.8 m. Benches come with the furniture rows; ORRA-0264 lamps hang well over it.
* **ORRA-0300_StoneWashBasin**: Stone basin on a painted stand, 1.02 x 0.56 m, rim at 0.88 m, brass tap, waste pipe, cloth, soap, a crock and a bucket below. Water is its own slot.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 38 passed clean, 6 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0259_StormDrainOutlet: degenerate_triangles: 16 of 18876 triangles have (near) zero area
* ORRA-0252_WallRotor_Sails: texel_density: M_BM_RopeFibre: 3.37x the density its 0.125 m tile implies
* ORRA-0253_WindHouse_Sails: texel_density: M_BM_RopeFibre: 3.35x the density its 0.125 m tile implies
* ORRA-0284_BakerPrepCounter: texel_density: M_BM_RopeFibre: 3.29x the density its 0.125 m tile implies
* ORRA-0286_KneadingBoard: texel_density: M_BM_CandleWax: 8.04x the density its 0.25 m tile implies
* ORRA-0292_StoneMortar: uv_area: 36 of 2696 triangles (1.34%) have no UV area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, glass and glow are untested there.
* The rotors, the lever and all doors are not animated. Doors of cabinets, stove, sheds and ovens are closed and part of their mesh.
* `ORRA-0245`, `ORRA-0253` and `ORRA-0260` are not enterable. Behind the shed window is no room; use the opaque window glass.
* The catalog calls 0253 a generator housing. The model has a hut, a mast and a rotor; no machine is modelled inside.
* The pipe kit has no T-piece and no wall bracket for vertical runs yet.
* Loaves, roots and jars are fixed parts of their shelf or stack. Single loaves come with the food rows of the catalog.
* `ORRA-0255` and `ORRA-0256` are close relatives of the lamps in Batch_009. They were drawn differently on purpose; the catalog asks for both.

## Changes

* 2026-12-26: the wall plates of ORRA-0256 (lantern) and ORRA-0289 (cookware rack) had stuck 3 cm and 1.2 cm into the wall. They now lie flat on y = 0. No other mesh changed.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0257_UtilityCabinet`, `0297_PantryCabinet` and `0298_SpiceRack`: a thin loose tongue inside the boards closes the open joints of 4 mm, so no light comes through in the back and the sides. The back of `0298` now reaches the top shelf. Origin, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the leg brace of `0254_SolarWaterFrame` (24 mm; its front legs also no longer come through the back plate into the glazed box) and the scrolls under the plate rack of `0281_CastIronRange` (they sit against the plate now). In `0253_WindHouse` the cap lies on its beams, the millstone hangs on its spindle and in `0282_BreadOven` the firewood is stacked so that every log rests on others. Origin, module size, connection points, collision and material names are unchanged.
