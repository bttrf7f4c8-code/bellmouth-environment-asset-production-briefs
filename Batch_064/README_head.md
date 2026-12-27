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
