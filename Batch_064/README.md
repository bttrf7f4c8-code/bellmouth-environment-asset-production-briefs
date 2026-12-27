# Batch_064 - Tileable surfaces and decals: damp, aged and patched versions

Catalog rows **ORRA-1961 to 1980** (variant V4, damp or rain-exposed), **ORRA-2461 to 2480** (V5, aged by minerals, weather or use) and **ORRA-2961 to 2980** (V6, patched or kept clean): 48 tileable materials and 12 decals. They extend the surfaces of Batch_016 (`ORRA-0461` to `0480`) and Batch_042.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## What the three states are
**None of these maps is an older map with a filter over it.** Each one is drawn on its own, with its own layout and height map.
* **Damp (V4):** rain, spray, tide or seepage. Water darkens the pores, stands in the low places, hangs as drops on paint, glaze and oiled cloth, and feeds moss and algae.
* **Aged (V5):** salt, lime, iron, frost, sun and feet over many years. Honeycombed limestone, copper crust, polished setts, planks worn down to the knots.
* **Patched or clean (V6):** somebody looks after it. New pointing, riveted patches, darned sailcloth, reset paving, a cliff made safe with a stone plug.

## Tile sizes
| Row | Damp (V4) | Aged (V5) | Patched or clean (V6) |
|---|---|---|---|
| 61 Limestone masonry | `LimestoneRainWet`, 2 m | `LimestoneHoneycomb`, 2 m | `LimestoneRepointed`, 2 m |
| 62 Plaster | `PlasterRainSoaked`, 2 m | `PlasterMineralBloom`, 2 m | `PlasterPatchedFields`, 2 m |
| 63 Painted timber | `PaintedBoardsWet`, 1 m | `PaintGhostSilverWood`, 1 m | `PaintRepaintedBoards`, 1 m |
| 64 Copper | `CopperRainStreaked`, 2 m | `CopperSeaCrust`, 1 m | `CopperRivetedPatches`, 2 m |
| 65 Iron | `IronPanelRainWet`, 1 m | `IronPittedBulkhead`, 1 m | `IronPanelRepainted`, 1 m |
| 66 Glazed tile | `GlazedTileRainBeads`, 0.8 m | `GlazedTileCrazedOld`, 1 m | `GlazedTileReplaced`, 1 m |
| 67 Clay roof tile | `ClayRoofMossWet`, 2 m | `ClayRoofLichened`, 2 m | `ClayRoofRepaired`, 2 m |
| 68 Sailcloth | `SailclothHalfSoaked`, 0.4 m | `SailclothSunBleached`, 0.8 m | `SailclothDarned`, 0.6 m |
| 69 Rope | `RopeSoakedSlime`, 0.24 m | `RopeFrayedGrey`, 0.3 m | `RopeServedSpliced`, 0.3 m |
| 70 River sediment | `SiltWaterFilm`, 2 m | `MudCrackedSalted`, 2 m | `SiltRakedLanding`, 2 m |
| 71 Farm soil | `SoilRainPuddled`, 2 m | `SoilBeatenFloor`, 2 m | `SoilPatchedStraw`, 2 m |
| 72 Cobbles | `CobblesRainPooled`, 2 m | `CobblesWornLoaves`, 2 m | `CobblesRelaidPatch`, 2 m |
| 73 Stone path | `StonePathDamp`, 2 m | `StonePathWornHollow`, 3 m | `StonePathReset`, 2 m |
| 74 Old planks | `PlanksRainSoaked`, 2 m | `PlanksWornTrack`, 2 m | `PlanksReplacedBoards`, 2 m |
| 75 Shingle | `ShingleTideWet`, 1 m | `ShingleBeachrock`, 1 m | `ShingleRakedWalk`, 1 m |
| 76 Cliff | `CliffSeepage`, 4 m | `CliffMineralVeins`, 4 m | `CliffStabilised`, 4 m |
| 77 Moss decal | `DecalMossWetCushions`, 1 m | `DecalMossDryRings`, 1 m | `DecalMossScraped`, 1 m |
| 78 Damp decal | `DecalRainStreaks`, 2 m | `DecalLimeCurtain`, 2 m | `DecalLimewashOverDamp`, 2 m |
| 79 Dirt and wear decal | `DecalWetMudPrints`, 1.6 m | `DecalThresholdWear`, 1.5 m | `DecalScrubbedPatch`, 1.5 m |
| 80 Crack decal | `DecalCrackWeeping`, 1 m | `DecalCrackCrumbled`, 1 m | `DecalCrackPointed`, 1 m |

Surfaces are 2048 px, decals 1024 px. The real height range of every surface is in `height_ranges_mm.json` and in `manifest.json` (`height_range_mm`).

## Files
| File | Content | Import |
|---|---|---|
| `T_BM_<name>_BC` | base colour; for decals with opacity in the alpha channel | sRGB on |
| `T_BM_<name>_N` | normal, DirectX green | Normalmap |
| `T_BM_<name>_ORM` | occlusion, roughness, metallic | sRGB off, Masks |
| `T_BM_<name>_H` | height, black = lowest (not for decals) | sRGB off, Grayscale |

The product is the **texture set**, not the mesh. Every row has a sample panel of exactly one tile, so you can judge the material at true size. Panels with a relief of 12 mm or more are really raised by the height map; flatter ones are plain boards. Do not place the panels in the level.

## Unreal setup for the surfaces
Make one instance of `M_BM_Master` per surface (`UNREAL_IMPORT.md`, section 4) and set the tile size from the table.
```
UV        = world or mesh UV in metres / TileSize
Height    = H.r * RangeMM / 10                    // centimetres, from height_ranges_mm.json
Ground near the player:  Nanite tessellation: Displacement = H.r, Magnitude = RangeMM / 10, Center = 0.5
Walls and roofs:         no displacement; bump offset with the same range where depth is needed close up
```
**Water is already in the damp maps:** the colour is darkened, the roughness lowered and the puddles are flat in the normal map. Do not run them through a second wetness function, or they turn black. The master material's own wetness (vertex colour R) belongs on the dry surfaces.

**Dry and damp in one wall.** The damp maps have their own layout, so blend them only where the pattern may change: plaster, copper, iron, soil, silt. For masonry, tiles, paving and boards change the material at a corner, a pilaster, a kerb or a course line.
```
Mask      = saturate((VertexColor.R - 1 + H_damp.r) / 0.2 + 1)      // the low places get wet first
BaseColor = lerp(DryBC, DampBC, Mask)         Normal, ORM the same way
```
**Displacement costs time on every pixel it covers.** Nothing was measured, because there is no Unreal here.

## Unreal setup for the decals
```
Material domain  Deferred Decal          Blend mode  Translucent
BaseColor = BC.rgb     Opacity = BC.a * Strength     Normal = N     Roughness = ORM.g
```
| Decal | DecalSize (half sizes, cm) | Direction |
|---|---|---|
| `DecalMossWetCushions` | (10, 50, 50) | the heavy side sits on a ledge or a joint |
| `DecalRainStreaks` | (20, 100, 100) | source at the top edge, never turned |
| `DecalWetMudPrints` | (20, 80, 80) | free, on the ground |
| `DecalCrackWeeping` | (10, 50, 50) | water runs down, never turned |
| `DecalMossDryRings` | (10, 50, 50) | free |
| `DecalLimeCurtain` | (20, 100, 100) | upper edge on a joint, never turned |
| `DecalThresholdWear` | (20, 75, 75) | on the ground; the door is at the upper edge |
| `DecalCrackCrumbled` | (10, 50, 50) | free |
| `DecalMossScraped` | (10, 50, 50) | the strokes run up and down |
| `DecalLimewashOverDamp` | (20, 100, 100) | lower edge on the ground |
| `DecalScrubbedPatch` | (20, 75, 75) | free, on the ground |
| `DecalCrackPointed` | (10, 50, 50) | free, may be mirrored |

* The colour runs on under the transparent parts, so distant mip levels get no dark rim.
* On Nanite meshes and for many copies use the card as a mesh decal: blend mode Masked with BC.a as opacity mask, 2 mm in front of the surface. `DecalRainStreaks` and `DecalScrubbedPatch` are mostly half transparent and need the translucent decal.
* Decals need `Support Decal Buffer` in the project settings. Ask before you change that in the live project.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1961_LimestoneRainWet | primary | 2 x 0.08 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1962_PlasterRainSoaked | primary | 2 x 0.03 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1963_PaintedBoardsWet | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1964_CopperRainStreaked | primary | 2 x 0.07 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1965_IronPanelRainWet | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1966_GlazedTileRainBeads | primary | 0.8 x 0.03 x 0.8 | 0.8 x 0 x 0.8 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1967_ClayRoofMossWet | primary | 2 x 0.1 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1968_SailclothHalfSoaked | primary | 0.4 x 0.02 x 0.4 | 0.4 x 0 x 0.4 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1969_RopeSoakedSlime | primary | 0.24 x 0.08 x 0.24 | 0.24 x 0 x 0.24 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1970_SiltWaterFilm | primary | 2 x 2 x 0.07 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1971_SoilRainPuddled | primary | 2 x 2 x 0.07 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1972_CobblesRainPooled | primary | 2 x 2 x 0.09 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1973_StonePathDamp | primary | 2 x 2 x 0.09 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1974_PlanksRainSoaked | primary | 2 x 2 x 0.08 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1975_ShingleTideWet | primary | 1 x 1 x 0.07 | 1 x 1 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1976_CliffSeepage | primary | 4 x 0.16 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1977_DecalMossWetCushions | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-1978_DecalRainStreaks | primary | 2 x 0 x 2 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-1979_DecalWetMudPrints | primary | 1.6 x 1.6 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-1980_DecalCrackWeeping | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-2461_LimestoneHoneycomb | primary | 2 x 0.12 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2462_PlasterMineralBloom | primary | 2 x 0.03 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2463_PaintGhostSilverWood | primary | 1 x 0.07 x 1 | 1 x 0 x 1 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2464_CopperSeaCrust | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2465_IronPittedBulkhead | primary | 1 x 0.07 x 1 | 1 x 0 x 1 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2466_GlazedTileCrazedOld | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2467_ClayRoofLichened | primary | 2 x 0.11 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2468_SailclothSunBleached | primary | 0.8 x 0.03 x 0.8 | 0.8 x 0 x 0.8 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2469_RopeFrayedGrey | primary | 0.3 x 0.08 x 0.3 | 0.3 x 0 x 0.3 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2470_MudCrackedSalted | primary | 2 x 2 x 0.1 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2471_SoilBeatenFloor | primary | 2 x 2 x 0.08 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2472_CobblesWornLoaves | primary | 2 x 2 x 0.1 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2473_StonePathWornHollow | primary | 3 x 3 x 0.11 | 3 x 3 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2474_PlanksWornTrack | primary | 2 x 2 x 0.09 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2475_ShingleBeachrock | primary | 1 x 1 x 0.07 | 1 x 1 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2476_CliffMineralVeins | primary | 4 x 0.16 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2477_DecalMossDryRings | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-2478_DecalLimeCurtain | primary | 2 x 0 x 2 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-2479_DecalThresholdWear | primary | 1.5 x 1.5 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-2480_DecalCrackCrumbled | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-2961_LimestoneRepointed | primary | 2 x 0.03 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2962_PlasterPatchedFields | primary | 2 x 0.03 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2963_PaintRepaintedBoards | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2964_CopperRivetedPatches | primary | 2 x 0.03 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2965_IronPanelRepainted | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2966_GlazedTileReplaced | primary | 1 x 0.03 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2967_ClayRoofRepaired | primary | 2 x 0.1 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2968_SailclothDarned | primary | 0.6 x 0.03 x 0.6 | 0.6 x 0 x 0.6 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2969_RopeServedSpliced | primary | 0.3 x 0.09 x 0.3 | 0.3 x 0 x 0.3 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2970_SiltRakedLanding | primary | 2 x 2 x 0.08 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2971_SoilPatchedStraw | primary | 2 x 2 x 0.08 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2972_CobblesRelaidPatch | primary | 2 x 2 x 0.09 | 2 x 2 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2973_StonePathReset | primary | 2 x 2 x 0.03 | 2 x 2 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2974_PlanksReplacedBoards | primary | 2 x 2 x 0.03 | 2 x 2 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2975_ShingleRakedWalk | primary | 1 x 1 x 0.07 | 1 x 1 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-2976_CliffStabilised | primary | 4 x 0.16 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-2977_DecalMossScraped | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-2978_DecalLimewashOverDamp | primary | 2 x 0 x 2 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-2979_DecalScrubbedPatch | primary | 1.5 x 1.5 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-2980_DecalCrackPointed | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |

### Notes per asset

* **ORRA-1961_LimestoneRainWet**: Ashlar wall in steady rain: dark run-off below every joint, drops on dry faces, green in the joints. For sea-facing walls, bridge piers and the pump hall.
* **ORRA-1962_PlasterRainSoaked**: Lime plaster that has drunk rain from above; the wet field ends in a pale salt line. For garden walls, backs of houses and passages.
* **ORRA-1963_PaintedBoardsWet**: Painted boards with standing drops and running trails; swollen edges, bare wood dark with water. For doors, sheds and boat houses in rain.
* **ORRA-1964_CopperRainStreaked**: Copper sheet with brown and green run-off that starts at the seams. For roofs, gutters and tanks after rain.
* **ORRA-1965_IronPanelRainWet**: Riveted green iron panel, wet: drops on the paint, water held along the rivets, rust that begins to bleed. For the market hall, gates and pipes.
* **ORRA-1966_GlazedTileRainBeads**: Glazed wall tiles with condensation drops and running water. For baths, fish market, kitchens and pump halls.
* **ORRA-1967_ClayRoofMossWet**: Flat clay roof tiles, soaked, with cushions of moss at the lower edges and algae in the overlaps. The tiles overlap downwards: keep up up.
* **ORRA-1968_SailclothHalfSoaked**: Sailcloth half soaked: dark wet fields, dry light ones, drops still standing on the dry cloth. For awnings, covers and sails.
* **ORRA-1969_RopeSoakedSlime**: Laid rope that lives in the tide: dark, slimy, with green between the strands. Put it on a tube; one fifth of the V range is one rope.
* **ORRA-1970_SiltWaterFilm**: River silt at the edge of the water: ripples that stick out of a thin film of water. For landing places and mud banks.
* **ORRA-1971_SoilRainPuddled**: Farm soil after a shower with joined shallow puddles, marks of drops and pressed-in straw. For yards, gateways and field paths.
* **ORRA-1972_CobblesRainPooled**: Round cobbles with water standing in the low joints. For yards, slipways and side streets in rain.
* **ORRA-1973_StonePathDamp**: Path of irregular flags, damp in patches, moss in the joints. For gardens, quiet yards and river walks.
* **ORRA-1974_PlanksRainSoaked**: Planks that have been rained on for days: swollen, dark, slippery green at the seams. Boards run left to right. For quays, decks and bridges.
* **ORRA-1975_ShingleTideWet**: Shingle at the tide line, still glossy from the last wave, with shell pieces and threads of weed. For the lowest strip of a beach.
* **ORRA-1976_CliffSeepage**: Bedded cliff with three wet clay seams; water runs dark and green over the beds below. Use world-aligned mapping so that the beds stay level.
* **ORRA-1977_DecalMossWetCushions**: Swollen moss cushions with drops, 1 m. The heavy side belongs on a ledge or a joint; can be turned a little.
* **ORRA-1978_DecalRainStreaks**: Fresh rain running down a wall, 2 m: thin, glossy, hardly coloured. The source is at the top edge; do not turn it.
* **ORRA-1979_DecalWetMudPrints**: Three pairs of wet muddy shoe prints with spatter, 1.6 m. Turn it freely.
* **ORRA-1980_DecalCrackWeeping**: Crack that weeps: water, lime and algae run from it, 1 m. The water runs down; do not turn it.
* **ORRA-2461_LimestoneHoneycomb**: Soft limestone eaten out into honeycombs by salt wind, harder blocks between still whole. For the harbour front, sea walls and old towers.
* **ORRA-2462_PlasterMineralBloom**: Very old lime plaster with salt fields, ochre bloom and a dark crust along their edge. For cellars, passages and the oldest houses.
* **ORRA-2463_PaintGhostSilverWood**: Boards that have lost nearly all paint; silver wood with paint left only in the grain. For fences, sheds and shutters on the sea side.
* **ORRA-2464_CopperSeaCrust**: Sea-worn copper with a thick crust that scales off in plates. For domes, lamp hoods and flashings at the harbour.
* **ORRA-2465_IronPittedBulkhead**: Riveted bulkhead eaten by salt water, one strip polished by hands and ropes. For old hulls, sheet walls and mooring gear.
* **ORRA-2466_GlazedTileCrazedOld**: Old glazed tiles: fine net of cracks with tea-brown lines, chipped corners, two tones. For old kitchens, stoves and wells.
* **ORRA-2467_ClayRoofLichened**: Clay roof tiles with lichen in grey, ochre and orange, edges rounded by frost. The tiles overlap downwards: keep up up.
* **ORRA-2468_SailclothSunBleached**: Sailcloth bleached by years of sun: broken threads, folds with grey dirt, thin places. For old covers and sails.
* **ORRA-2469_RopeFrayedGrey**: Dry grey rope with loose, broken yarns. Put it on a tube; the picture shows parallel turns.
* **ORRA-2470_MudCrackedSalted**: Silt that has dried into curled plates with a bloom of salt. For the highest edge of mud banks, only in small places.
* **ORRA-2471_SoilBeatenFloor**: Floor of beaten earth, trodden smooth for generations, with ash rubbed in. For sheds, forges, cellars and old farm rooms.
* **ORRA-2472_CobblesWornLoaves**: Setts worn round like loaves and polished along the wheel lines. The wheel lines run up and down. For the oldest streets.
* **ORRA-2473_StonePathWornHollow**: Path of large flags with a hollow worn along the middle, lichen at the sides. It runs up and down the picture, 3 m wide; do not repeat it across.
* **ORRA-2474_PlanksWornTrack**: Planks worn by feet: soft wood gone, knots and nails stand up. Boards run left to right. For old quays, stairs and shop floors.
* **ORRA-2475_ShingleBeachrock**: Old beach glued together by iron and lime, pebbles and shells in a rusty crust. For rock platforms above the tide.
* **ORRA-2476_CliffMineralVeins**: Weathered beds with white mineral veins and rust-brown iron bands that stand out as ribs. Keep the beds level.
* **ORRA-2477_DecalMossDryRings**: Dry moss in rings with bare middles, 1 m. For roofs, wall tops and stones in the sun. Turn it freely.
* **ORRA-2478_DecalLimeCurtain**: Lime carried out of a joint over many years: white curtains with ripples, 2 m. The upper edge lies on the joint; do not turn it.
* **ORRA-2479_DecalThresholdWear**: Wear in front of a door, 1.5 m: pale polished tongue, dark grime at both sides, scratches of the door leaf. The door is at the upper edge.
* **ORRA-2480_DecalCrackCrumbled**: Old crack with crumbled edges, sand inside and lichen along it, 1 m. Turn it freely.
* **ORRA-2961_LimestoneRepointed**: Old wall in good care: washed stones, fresh pale pointing, three new blocks and one stone with an inlaid piece.
* **ORRA-2962_PlasterPatchedFields**: Lime plaster mended over the years: four fields and a filled crack, each in its own lime, thinly limewashed.
* **ORRA-2963_PaintRepaintedBoards**: Boards painted again: even green coat, old scars filled and showing softly, one new board that has only its grey priming.
* **ORRA-2964_CopperRivetedPatches**: Copper sheets kept tight with riveted patches of newer metal and one soldered seam. For tanks, roofs and pans.
* **ORRA-2965_IronPanelRepainted**: Green iron panel in service: thick new paint over old pits, one screwed-on patch in red primer, one sanded and primed spot.
* **ORRA-2966_GlazedTileReplaced**: Eight-sided tiles with small square stones between; some have been replaced in slightly wrong colours, two are cracked and glued.
* **ORRA-2967_ClayRoofRepaired**: Tile roof after a repair: a ragged field of new tiles, single slates and lead sheets, mortar dabs, moss brushed off. Keep up up.
* **ORRA-2968_SailclothDarned**: Washed sailcloth, mended by hand: two darned places, a rent closed with fishbone stitches, a sewn-on patch, 0.6 m.
* **ORRA-2969_RopeServedSpliced**: Ropes in good order: ends served with tarred twine and light cord, one long splice, one new rope beside the old ones.
* **ORRA-2970_SiltRakedLanding**: Silt of a kept landing place, raked in wavy lines, with two washed-out holes filled with sand and shell grit and a few bird tracks.
* **ORRA-2971_SoilPatchedStraw**: Yard of trodden earth after repair: two hollows filled with fresh soil, beaten flat and strewn with straw.
* **ORRA-2972_CobblesRelaidPatch**: Street of setts after a repair: a field set again with new pale stones among the old ones, sand swept over the joints.
* **ORRA-2973_StonePathReset**: Path in care: washed flags set level, joints filled with pale grit, two broken flags replaced by groups of small setts.
* **ORRA-2974_PlanksReplacedBoards**: Deck or floor with new boards and a let-in piece between scrubbed old ones, seams filled with pitch. Boards run left to right.
* **ORRA-2975_ShingleRakedWalk**: Washed shingle on a kept walk, raked in low ridges, no sand and no weed on top. The ridges run left to right.
* **ORRA-2976_CliffStabilised**: Cliff made safe above a path: a hollow walled up, joints pointed with lime, iron bolts with square plates. Keep the beds level.
* **ORRA-2977_DecalMossScraped**: Moss that has been scraped back with a blade, 1 m; clean stone in the strokes, crumbs left behind.
* **ORRA-2978_DecalLimewashOverDamp**: Damp foot of a wall after treatment: fresh limewash in crossing brush strokes, 2 m; the old tide line shows faintly. The lower edge stands on the ground.
* **ORRA-2979_DecalScrubbedPatch**: Cleaned place on a dirty floor, 1.5 m: pale oval with arcs of the brush and a dried rim of grey water. Turn it freely.
* **ORRA-2980_DecalCrackPointed**: Crack closed with pale lime, 1 m; two plaster bridges with scratched counting marks show whether it still moves.

## Materials

| Slot | Tile (m) | Map size |
|---|---|---|
| M_BM_ClayRoofLichened | 2.0 | 2048 px |
| M_BM_ClayRoofMossWet | 2.0 | 2048 px |
| M_BM_ClayRoofRepaired | 2.0 | 2048 px |
| M_BM_CliffMineralVeins | 4.0 | 2048 px |
| M_BM_CliffSeepage | 4.0 | 2048 px |
| M_BM_CliffStabilised | 4.0 | 2048 px |
| M_BM_CobblesRainPooled | 2.0 | 2048 px |
| M_BM_CobblesRelaidPatch | 2.0 | 2048 px |
| M_BM_CobblesWornLoaves | 2.0 | 2048 px |
| M_BM_CopperRainStreaked | 2.0 | 2048 px |
| M_BM_CopperRivetedPatches | 2.0 | 2048 px |
| M_BM_CopperSeaCrust | 1.0 | 2048 px |
| M_BM_DecalCrackCrumbled | 1.0 | 1024 px |
| M_BM_DecalCrackPointed | 1.0 | 1024 px |
| M_BM_DecalCrackWeeping | 1.0 | 1024 px |
| M_BM_DecalLimeCurtain | 2.0 | 1024 px |
| M_BM_DecalLimewashOverDamp | 2.0 | 1024 px |
| M_BM_DecalMossDryRings | 1.0 | 1024 px |
| M_BM_DecalMossScraped | 1.0 | 1024 px |
| M_BM_DecalMossWetCushions | 1.0 | 1024 px |
| M_BM_DecalRainStreaks | 2.0 | 1024 px |
| M_BM_DecalScrubbedPatch | 1.5 | 1024 px |
| M_BM_DecalThresholdWear | 1.5 | 1024 px |
| M_BM_DecalWetMudPrints | 1.6 | 1024 px |
| M_BM_GlazedTileCrazedOld | 1.0 | 2048 px |
| M_BM_GlazedTileRainBeads | 0.8 | 2048 px |
| M_BM_GlazedTileReplaced | 1.0 | 2048 px |
| M_BM_IronPanelRainWet | 1.0 | 2048 px |
| M_BM_IronPanelRepainted | 1.0 | 2048 px |
| M_BM_IronPittedBulkhead | 1.0 | 2048 px |
| M_BM_LimestoneHoneycomb | 2.0 | 2048 px |
| M_BM_LimestoneRainWet | 2.0 | 2048 px |
| M_BM_LimestoneRepointed | 2.0 | 2048 px |
| M_BM_MudCrackedSalted | 2.0 | 2048 px |
| M_BM_PaintGhostSilverWood | 1.0 | 2048 px |
| M_BM_PaintRepaintedBoards | 1.0 | 2048 px |
| M_BM_PaintedBoardsWet | 1.0 | 2048 px |
| M_BM_PlanksRainSoaked | 2.0 | 2048 px |
| M_BM_PlanksReplacedBoards | 2.0 | 2048 px |
| M_BM_PlanksWornTrack | 2.0 | 2048 px |
| M_BM_PlasterMineralBloom | 2.0 | 2048 px |
| M_BM_PlasterPatchedFields | 2.0 | 2048 px |
| M_BM_PlasterRainSoaked | 2.0 | 2048 px |
| M_BM_RopeFrayedGrey | 0.3 | 2048 px |
| M_BM_RopeServedSpliced | 0.3 | 2048 px |
| M_BM_RopeSoakedSlime | 0.24 | 1024 px |
| M_BM_SailclothDarned | 0.6 | 2048 px |
| M_BM_SailclothHalfSoaked | 0.4 | 1024 px |
| M_BM_SailclothSunBleached | 0.8 | 2048 px |
| M_BM_ShingleBeachrock | 1.0 | 2048 px |
| M_BM_ShingleRakedWalk | 1.0 | 2048 px |
| M_BM_ShingleTideWet | 1.0 | 2048 px |
| M_BM_SiltRakedLanding | 2.0 | 2048 px |
| M_BM_SiltWaterFilm | 2.0 | 2048 px |
| M_BM_SoilBeatenFloor | 2.0 | 2048 px |
| M_BM_SoilPatchedStraw | 2.0 | 2048 px |
| M_BM_SoilRainPuddled | 2.0 | 2048 px |
| M_BM_StonePathDamp | 2.0 | 2048 px |
| M_BM_StonePathReset | 2.0 | 2048 px |
| M_BM_StonePathWornHollow | 3.0 | 2048 px |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 60 passed clean, 0 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.


## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Where they go
| Place | Surfaces |
|---|---|
| Harbour | `LimestoneRainWet`, `PlanksRainSoaked`, `ShingleTideWet`, `LimestoneHoneycomb`, `CopperSeaCrust`, `IronPittedBulkhead`, `RopeFrayedGrey`, `CopperRivetedPatches`, `RopeServedSpliced`, `DecalLimewashOverDamp` |
| Streets and yards | `PlasterRainSoaked`, `CobblesRainPooled`, `DecalWetMudPrints`, `PlasterMineralBloom`, `CobblesWornLoaves`, `DecalThresholdWear`, `PlasterPatchedFields`, `CobblesRelaidPatch`, `DecalCrackPointed` |
| Pump hall, fish market, baths | `CopperRainStreaked`, `IronPanelRainWet`, `GlazedTileRainBeads`, `GlazedTileCrazedOld`, `IronPanelRepainted`, `GlazedTileReplaced` |
| Roofs | `ClayRoofMossWet`, `ClayRoofLichened`, `DecalMossDryRings`, `ClayRoofRepaired` |
| Farm, garden and paths | `SoilRainPuddled`, `StonePathDamp`, `SoilBeatenFloor`, `StonePathWornHollow`, `SoilPatchedStraw`, `StonePathReset`, `ShingleRakedWalk` |
| River and cliffs | `SiltWaterFilm`, `CliffSeepage`, `DecalCrackWeeping`, `MudCrackedSalted`, `ShingleBeachrock`, `CliffMineralVeins`, `SiltRakedLanding`, `CliffStabilised`, `DecalMossScraped` |

## Surfaces with a direction
Up stays up on both masonry walls with run-off (`LimestoneRainWet`, `PlasterRainSoaked`), on all roof tiles, on `CopperRainStreaked`, `IronPanelRainWet`, `CliffSeepage`, `CliffMineralVeins`, `CliffStabilised` and on the decals marked above. Boards of `PlanksRainSoaked`, `PlanksWornTrack`, `PlanksReplacedBoards` run left to right, those of `PaintedBoardsWet`, `PaintGhostSilverWood`, `PaintRepaintedBoards` up and down. `StonePathWornHollow` is a path of its own width: it repeats along, not across. The wheel lines of `CobblesWornLoaves` run up and down.

## Pictures
`previews/<name>.png` shows the sample panel, `<name>_detail.png` a close view. The white figure and the cube are for scale only and stand only next to the larger panels. The narrow edges of the lying boards only stretch the outermost strip of the map; that is the board, not the texture.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. Missing texture sets are drawn first; all of them together take about three quarters of an hour on one processor core.

## Tests
* **Re-import:** all 60 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Seams:** the opposite edges of every tiling map were compared pixel by pixel. Two normal maps (`RopeSoakedSlime`, `RopeServedSpliced`) show a step there; it was looked at and lies exactly in the groove between two ropes. The decals `LimeCurtain`, `LimewashOverDamp`, `RainStreaks` and `ThresholdWear` run out at an edge on purpose and are not meant to tile.
* **Brightness:** mean linear colour of the base maps. The darkest are `IronPanelRainWet` .016, `IronPanelRepainted` .022, `DecalMossWetCushions` .024, `IronPittedBulkhead` .027, `DecalWetMudPrints` and `SoilRainPuddled` .028, `RopeSoakedSlime` .029; all others are at .031 or above. Wet and dark painted surfaces really are that dark, but if one drowns in shadow in the engine, lift its base colour first.

## Known weak points
* Nothing here has been seen in Unreal: scale, displacement, decals and materials are untested there.
* **Large areas show the repeat,** and more so than with plain surfaces, because every map has a few things the eye finds again: the plug in `CliffStabilised`, the red patch in `IronPanelRepainted`, the new boards in `PlanksReplacedBoards`, the four fields in `PlasterPatchedFields`. Use them on single walls and short stretches, next to the plain surfaces of Batch_016.
* **Puddles are part of the picture.** They do not move, reflect only what roughness and the engine's reflections give them, and lie wrong on a slope. Use `SoilRainPuddled` and `CobblesRainPooled` on level ground only.
* The sample panels repeat, on purpose. They are test boards, not modelled objects. The manifest marks them `material_sample`, the decal cards `decal_card`.
* Relief of more than about 5 cm looks wrong at grazing angles without displacement: the three cliffs and `LimestoneHoneycomb`. The outline of a wall stays straight. Near the player use modelled pieces.
* The rope maps are flat pictures of parallel ropes. Put them on a tube.
