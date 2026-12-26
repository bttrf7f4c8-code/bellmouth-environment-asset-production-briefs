# Batch_042 - Tileable surfaces and decals: fine and coarse versions

Catalog rows **ORRA-0961 to ORRA-0980** (variant V2, fine-scale microdetail) and **ORRA-1461 to ORRA-1480** (variant V3, coarse-scale relief): 32 tileable materials and 8 decals. They extend the surfaces of Batch_016 (`ORRA-0461` to `0480`).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## What fine and coarse mean here
**The fine and coarse versions are not the old maps at another scale.** Each one is drawn on its own.
* **Fine** maps are for things the player stands next to: a door frame, a table top, a rope handle. Tiles are 0.16 to 0.8 m wide, 1024 px, about 1300 to 6400 px per metre.
* **Coarse** maps carry big forms: rough-faced quay blocks, cart ruts, thick rock beds. Tiles are 1 to 6 m wide, 2048 px, about 340 to 2050 px per metre.

## Tile sizes
| Row | Fine (V2, 1024 px) | Coarse (V3, 2048 px) |
|---|---|---|
| 61 Limestone masonry | `LimestoneTooled`, 0.6 m | `LimestoneRockFaced`, 4 m |
| 62 Plaster | `PlasterLimewash`, 0.5 m | `PlasterLostFields`, 4 m |
| 63 Painted timber | `PaintCrackled`, 0.5 m | `WeatherboardPaint`, 4 m |
| 64 Copper | `CopperHammered`, 0.4 m | `CopperStandingSeam`, 4 m |
| 65 Iron | `IronFlaked`, 0.4 m | `IronHullPlates`, 4 m |
| 66 Glazed tile | `CeramicScales`, 0.4 m | `CeramicReliefTile`, 2 m |
| 67 Clay roof tile | `ClayPlainTiles`, 0.5 m | `ClayBarrelRoof`, 4 m |
| 68 Sailcloth | `SailTwill`, 0.2 m | `SailclothPatched`, 2 m |
| 69 Rope | `RopePlaited`, 0.16 m | `HawserCableLaid`, 1 m |
| 70 River sediment | `SiltWormCasts`, 0.5 m | `MudflatRills`, 4 m |
| 71 Farm soil | `SoilTilth`, 0.5 m | `FarmLaneRuts`, 4 m |
| 72 Wet cobbles | `PebblePavingWet`, 0.8 m | `CobbleArcsWet`, 4 m |
| 73 Stone path | `PitchedStonePath`, 0.6 m | `FlagstonePathLarge`, 4 m |
| 74 Old planks | `OakPlankWorn`, 0.5 m | `WharfDeckHeavy`, 4 m |
| 75 Gravel | `PeaGravelShells`, 0.5 m | `StormBeachCobbles`, 4 m |
| 76 Cliff | `CliffLaminae`, 0.75 m | `CliffThickBeds`, 6 m |
| 77 Moss decal | `DecalMossTufts`, 0.4 m | `DecalMossBlanket`, 2 m |
| 78 Damp decal | `DecalDripsSalt`, 0.5 m | `DecalDampRising`, 2 m |
| 79 Dirt and wear decal | `DecalScuffsFine`, 0.5 m | `DecalFootTrack`, 2 m |
| 80 Crack decal | `DecalCrazingFine`, 0.4 m | `DecalCrackStepped`, 2 m |

The real height range of every surface is in `height_ranges_mm.json` and in `manifest.json` (`height_range_mm`).

## Files
| File | Content | Import |
|---|---|---|
| `T_BM_<name>_BC` | base colour; for decals with opacity in the alpha channel | sRGB on |
| `T_BM_<name>_N` | normal, DirectX green | Normalmap |
| `T_BM_<name>_ORM` | occlusion, roughness, metallic | sRGB off, Masks |
| `T_BM_<name>_H` | height, black = lowest (not for decals) | sRGB off, Grayscale |

The product is the **texture set**, not the mesh. Every row has a sample panel of exactly one tile, so you can judge the material at true size. The panels of the coarse surfaces are really raised by the height map. Do not place the panels in the level.

## Unreal setup for the surfaces
Make one instance of `M_BM_Master` per surface (`UNREAL_IMPORT.md`, section 4) and set the tile size from the table.
```
UV        = world or mesh UV in metres / TileSize
Height    = H.r * RangeMM / 10                    // centimetres, from height_ranges_mm.json
Ground near the player:  Nanite tessellation: Displacement = H.r, Magnitude = RangeMM / 10, Center = 0.5
Walls and roofs:         no displacement; bump offset with the same range where depth is needed close up
```
**Fine map as a second layer.** The best use of most fine maps is on top of an existing material near the camera:
```
Near      = 1 - smoothstep(300, 900, PixelDepth)            // centimetres
Normal    = BlendAngleCorrectedNormals(BaseNormal, lerp(FlatNormal, FineNormal, Near * 0.7))
BaseColor = Base * lerp(1, FineBC / FineAverage, Near * 0.5)     // FineAverage = the mean colour, a constant per map
```
This suits limestone, limewash, paint, iron, copper, twill, oak and cliff. The tiles, the paving and the plaited rope have their own pattern: use those as a material of their own.

**Displacement costs time on every pixel it covers.** Nothing was measured, because there is no Unreal here.

## Unreal setup for the decals
```
Material domain  Deferred Decal          Blend mode  Translucent
BaseColor = BC.rgb     Opacity = BC.a * Strength     Normal = N     Roughness = ORM.g
```
| Decal | DecalSize (half sizes, cm) | Direction |
|---|---|---|
| `DecalMossTufts` | (10, 20, 20) | the tufts sit on a level joint |
| `DecalDripsSalt` | (10, 25, 25) | leak at the top edge, never turned |
| `DecalScuffsFine` | (10, 25, 25) | free |
| `DecalCrazingFine` | (10, 20, 20) | free |
| `DecalMossBlanket` | (30, 100, 100) | top edge on the edge of a wall or ledge |
| `DecalDampRising` | (20, 100, 100) | bottom edge on the ground |
| `DecalFootTrack` | (20, 100, 100) | repeats left to right |
| `DecalCrackStepped` | (20, 100, 100) | upright, may be mirrored |

* The colour runs on under the transparent parts, so distant mip levels get no dark rim.
* On Nanite meshes and for many copies use the card as a mesh decal: blend mode Masked with BC.a as opacity mask, 2 mm in front of the surface.
* Decals need `Support Decal Buffer` in the project settings. Ask before you change that in the live project.
