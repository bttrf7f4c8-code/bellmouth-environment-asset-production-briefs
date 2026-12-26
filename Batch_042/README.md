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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0961_LimestoneTooled | primary | 0.6 x 0.03 x 0.6 | 0.6 x 0 x 0.6 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0962_PlasterLimewash | primary | 0.5 x 0.03 x 0.5 | 0.5 x 0 x 0.5 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0963_PaintCrackled | primary | 0.5 x 0.03 x 0.5 | 0.5 x 0 x 0.5 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0964_CopperHammered | primary | 0.4 x 0.02 x 0.4 | 0.4 x 0 x 0.4 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0965_IronFlaked | primary | 0.4 x 0.02 x 0.4 | 0.4 x 0 x 0.4 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0966_CeramicScales | primary | 0.4 x 0.02 x 0.4 | 0.4 x 0 x 0.4 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0967_ClayPlainTiles | primary | 0.5 x 0.03 x 0.5 | 0.5 x 0 x 0.5 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0968_SailTwill | primary | 0.2 x 0.01 x 0.2 | 0.2 x 0 x 0.2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0969_RopePlaited | primary | 0.16 x 0.01 x 0.16 | 0.16 x 0 x 0.16 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0970_SiltWormCasts | primary | 0.5 x 0.5 x 0.03 | 0.5 x 0.5 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-0971_SoilTilth | primary | 0.5 x 0.5 x 0.03 | 0.5 x 0.5 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-0972_PebblePavingWet | primary | 0.8 x 0.8 x 0.03 | 0.8 x 0.8 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-0973_PitchedStonePath | primary | 0.6 x 0.6 x 0.03 | 0.6 x 0.6 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-0974_OakPlankWorn | primary | 0.5 x 0.5 x 0.03 | 0.5 x 0.5 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-0975_PeaGravelShells | primary | 0.5 x 0.5 x 0.03 | 0.5 x 0.5 x 0 | 12 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-0976_CliffLaminae | primary | 0.75 x 0.03 x 0.75 | 0.75 x 0 x 0.75 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0977_DecalMossTufts | primary | 0.4 x 0 x 0.4 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-0978_DecalDripsSalt | primary | 0.5 x 0 x 0.5 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-0979_DecalScuffsFine | primary | 0.5 x 0.5 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-0980_DecalCrazingFine | primary | 0.4 x 0 x 0.4 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-1461_LimestoneRockFaced | primary | 4 x 0.13 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1462_PlasterLostFields | primary | 4 x 0.12 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1463_WeatherboardPaint | primary | 4 x 0.09 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1464_CopperStandingSeam | primary | 4 x 0.1 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1465_IronHullPlates | primary | 4 x 0.09 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1466_CeramicReliefTile | primary | 2 x 0.08 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1467_ClayBarrelRoof | primary | 4 x 0.17 x 4 | 4 x 0 x 4 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1468_SailclothPatched | primary | 2 x 0.07 x 2 | 2 x 0 x 2 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1469_HawserCableLaid | primary | 1 x 0.13 x 1 | 1 x 0 x 1 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1470_MudflatRills | primary | 4 x 4 x 0.11 | 4 x 4 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1471_FarmLaneRuts | primary | 4 x 4 x 0.19 | 4 x 4 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1472_CobbleArcsWet | primary | 4 x 4 x 0.09 | 4 x 4 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1473_FlagstonePathLarge | primary | 4 x 4 x 0.11 | 4 x 4 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1474_WharfDeckHeavy | primary | 4 x 4 x 0.14 | 4 x 4 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1475_StormBeachCobbles | primary | 4 x 4 x 0.16 | 4 x 4 x 0 | 52,482 | 1 | centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y) |
| ORRA-1476_CliffThickBeds | primary | 6 x 0.27 x 6 | 6 x 0 x 6 | 52,482 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-1477_DecalMossBlanket | primary | 2 x 0 x 2 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-1478_DecalDampRising | primary | 2 x 0 x 2 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-1479_DecalFootTrack | primary | 2 x 2 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-1480_DecalCrackStepped | primary | 2 x 0 x 2 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |

### Notes per asset

* **ORRA-0961_LimestoneTooled**: Small dressed limestone blocks with chisel strokes and a smooth margin. For door frames, window sills, plinths and hearths that the player stands next to.
* **ORRA-0962_PlasterLimewash**: Brushed limewash with hair cracks and blisters that show the older ochre coat. For rooms and house walls near the player.
* **ORRA-0963_PaintCrackled**: Green oil paint cracked into small scales over a cream undercoat and grey wood. For doors, shutters, boats and shop fronts seen close.
* **ORRA-0964_CopperHammered**: Copper beaten by hand, with shallow facets and green runs. For pots, basins, lamp shades and flashings.
* **ORRA-0965_IronFlaked**: Thick layered rust with a rest of dark mill skin. For bollards, rings, chains, old brackets and machine beds.
* **ORRA-0966_CeramicScales**: Hand-made scale tiles, 5 cm wide, in slate blue, sage and bone. For niches, fountains, counters and bath rooms.
* **ORRA-0967_ClayPlainTiles**: Flat clay tiles, five rows of 10 cm, with finger lines and lichen. For low eaves, wall caps and porches.
* **ORRA-0968_SailTwill**: Tight twill with a darned hole and a hem line, 160 threads on 20 cm. For awnings, bags, coats and sails within reach.
* **ORRA-0969_RopePlaited**: Plaited rope with single yarns and loose fibres. For fenders, mats and thick handles; for laid rope use ORRA-0469 or 1469.
* **ORRA-0970_SiltWormCasts**: Fresh silt with worm coils, breathing holes and first drying cracks. For the foot of banks and tidal steps.
* **ORRA-0971_SoilTilth**: Raked seed bed with crumbs, rootlets and straw. The furrows run up and down the picture, 5.6 cm apart.
* **ORRA-0972_PebblePavingWet**: Beach pebbles set on edge in wavy rows, wet. For door steps, courtyards and gutters.
* **ORRA-0973_PitchedStonePath**: Thin stones set on edge in short rows with sand and moss. For steep garden paths and thresholds.
* **ORRA-0974_OakPlankWorn**: Three old oak planks with growth rings, silver flecks, saw marks and worm holes. For tables, sills, benches and floors.
* **ORRA-0975_PeaGravelShells**: Fine beach gravel, 3 to 18 mm, with broken shells. For garden paths, plant pots and the edge of the water.
* **ORRA-0976_CliffLaminae**: Cliff rock with thin sloping layers and iron bands. A second, finer layer for cliffs that can be touched. Keep the beds level.
* **ORRA-0977_DecalMossTufts**: Moss that begins to grow: tufts with spore stalks along two joints, grey lichen between, 0.4 m. Put the line of tufts on a joint.
* **ORRA-0978_DecalDripsSalt**: Fine drip marks with chalky rims, 0.5 m. The leak is at the top edge: place it right below a joint, a pipe or a sill and do not turn it.
* **ORRA-0979_DecalScuffsFine**: Scratches, heel marks and rubbed-in dust, 0.5 m. For sills, steps, chests and counters. Turn it freely.
* **ORRA-0980_DecalCrazingFine**: Net of fine drying cracks with a few hollow and lost cells, 0.4 m. Turn, mirror and overlap it freely.
* **ORRA-1461_LimestoneRockFaced**: Quay-wall blocks up to 1.5 m long with a rough broken face, relief about 7 cm. For retaining walls, bridge piers and the harbour front.
* **ORRA-1462_PlasterLostFields**: House wall that has lost large fields of plaster, with rubble stone behind and two mortar patches. For backs of houses and yards.
* **ORRA-1463_WeatherboardPaint**: Overlapping weatherboards of 20 cm, green paint worn at the lower edges. For sheds, boat houses and gables. The boards overlap downwards: do not turn the picture.
* **ORRA-1464_CopperStandingSeam**: Standing-seam copper roof, bays of 50 cm, seams 3 cm high. Seams run up the slope. For halls, domes and porches seen from the street.
* **ORRA-1465_IronHullPlates**: Riveted plates of 2 x 1 m, dark green paint breaking open into rust. For ship sides, tanks, gates and the big pipes.
* **ORRA-1466_CeramicReliefTile**: Pressed wall tiles of 25 cm; two rows of raised bands join into long waves, then a plain row and a row with round knobs. For public baths, pump halls and wells.
* **ORRA-1467_ClayBarrelRoof**: Round cover tiles over trough tiles, rows of 36 cm, relief about 10 cm. For whole roofs seen from above and from far; near eaves use the modelled tiles.
* **ORRA-1468_SailclothPatched**: Working sail of several cloths with two tanned patches and a reef band with eyelets. Seams run up and down.
* **ORRA-1469_HawserCableLaid**: Thick mooring hawser, tarred, with weed: eight turns of 12.5 cm on 1 m. For a rope mesh use one eighth of the V range per turn.
* **ORRA-1470_MudflatRills**: River mud at low water with branching rills, standing water, cracked high ground and bird tracks.
* **ORRA-1471_FarmLaneRuts**: Farm lane with two ruts 1.4 m apart, hoof prints and puddles. It runs left to right; when it repeats across, the grassy banks meet.
* **ORRA-1472_CobbleArcsWet**: Street of 9 cm setts in arcs, with rain in the sunken places. The arcs open towards the top of the picture. For squares and streets seen from a distance; where people walk, use the modelled street pieces.
* **ORRA-1473_FlagstonePathLarge**: Path of split flagstones up to 1.2 m long with grass in the joints.
* **ORRA-1474_WharfDeckHeavy**: Quay decking of 28 cm beams with open gaps and iron bolts every 1.33 m. Beams run left to right.
* **ORRA-1475_StormBeachCobbles**: Top of a storm beach: stones from a fist to 35 cm, weed and driftwood.
* **ORRA-1476_CliffThickBeds**: Thick sandstone beds over undercut shale, 6 m, relief about 25 cm. Use world-aligned mapping so that the beds stay level.
* **ORRA-1477_DecalMossBlanket**: Thick moss that hangs over an edge, 2 m. The top of the picture lies on the edge of a wall, ledge or roof; do not turn it.
* **ORRA-1478_DecalDampRising**: Damp that rises from the ground, with salt lines, 2 m. The lower edge of the picture stands on the ground.
* **ORRA-1479_DecalFootTrack**: Trodden strip with two cart wheel lines and foot prints in both directions, 2 m. It repeats left to right without a seam and fades out above and below.
* **ORRA-1480_DecalCrackStepped**: Settlement crack that climbs in steps along the brick joints, with lost plaster on both sides, 2 m. Can be mirrored.

## Materials

| Slot | Tile (m) | Map size |
|---|---|---|
| M_BM_CeramicReliefTile | 2.0 | 2048 px |
| M_BM_CeramicScales | 0.4 | 1024 px |
| M_BM_ClayBarrelRoof | 4.0 | 2048 px |
| M_BM_ClayPlainTiles | 0.5 | 1024 px |
| M_BM_CliffLaminae | 0.75 | 1024 px |
| M_BM_CliffThickBeds | 6.0 | 2048 px |
| M_BM_CobbleArcsWet | 4.0 | 2048 px |
| M_BM_CopperHammered | 0.4 | 1024 px |
| M_BM_CopperStandingSeam | 4.0 | 2048 px |
| M_BM_DecalCrackStepped | 2.0 | 2048 px |
| M_BM_DecalCrazingFine | 0.4 | 1024 px |
| M_BM_DecalDampRising | 2.0 | 1024 px |
| M_BM_DecalDripsSalt | 0.5 | 1024 px |
| M_BM_DecalFootTrack | 2.0 | 1024 px |
| M_BM_DecalMossBlanket | 2.0 | 2048 px |
| M_BM_DecalMossTufts | 0.4 | 1024 px |
| M_BM_DecalScuffsFine | 0.5 | 1024 px |
| M_BM_FarmLaneRuts | 4.0 | 2048 px |
| M_BM_FlagstonePathLarge | 4.0 | 2048 px |
| M_BM_HawserCableLaid | 1.0 | 2048 px |
| M_BM_IronFlaked | 0.4 | 1024 px |
| M_BM_IronHullPlates | 4.0 | 2048 px |
| M_BM_LimestoneRockFaced | 4.0 | 2048 px |
| M_BM_LimestoneTooled | 0.6 | 1024 px |
| M_BM_MudflatRills | 4.0 | 2048 px |
| M_BM_OakPlankWorn | 0.5 | 1024 px |
| M_BM_PaintCrackled | 0.5 | 1024 px |
| M_BM_PeaGravelShells | 0.5 | 1024 px |
| M_BM_PebblePavingWet | 0.8 | 1024 px |
| M_BM_PitchedStonePath | 0.6 | 1024 px |
| M_BM_PlasterLimewash | 0.5 | 1024 px |
| M_BM_PlasterLostFields | 4.0 | 2048 px |
| M_BM_RopePlaited | 0.16 | 1024 px |
| M_BM_SailTwill | 0.2 | 1024 px |
| M_BM_SailclothPatched | 2.0 | 2048 px |
| M_BM_SiltWormCasts | 0.5 | 1024 px |
| M_BM_SoilTilth | 0.5 | 1024 px |
| M_BM_StormBeachCobbles | 4.0 | 2048 px |
| M_BM_WeatherboardPaint | 4.0 | 2048 px |
| M_BM_WharfDeckHeavy | 4.0 | 2048 px |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 40 passed clean, 0 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.


## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Where they go
| Place | Surfaces |
|---|---|
| Harbour | `LimestoneRockFaced`, `WharfDeckHeavy`, `IronHullPlates`, `HawserCableLaid`, `RopePlaited`, `SailclothPatched`, `StormBeachCobbles` |
| Streets and yards | `CobbleArcsWet`, `PebblePavingWet`, `PlasterLostFields`, `ClayBarrelRoof`, `DecalDampRising`, `DecalCrackStepped` |
| Pump hall and baths | `CopperStandingSeam`, `CeramicReliefTile`, `CeramicScales`, `CopperHammered`, `IronFlaked` |
| Rooms | `PlasterLimewash`, `OakPlankWorn`, `PaintCrackled`, `DecalScuffsFine`, `DecalCrazingFine` |
| Farm and paths | `FarmLaneRuts`, `SoilTilth`, `FlagstonePathLarge`, `PitchedStonePath`, `PeaGravelShells`, `DecalFootTrack` |
| River and cliffs | `MudflatRills`, `SiltWormCasts`, `CliffThickBeds`, `CliffLaminae`, `DecalMossBlanket` |

## Surfaces with a direction
Up stays up on `ClayPlainTiles`, `ClayBarrelRoof`, `WeatherboardPaint`, `CopperStandingSeam`, `CopperHammered`, `CliffThickBeds`, `CliffLaminae`, `IronHullPlates` and on the four decals marked above. `FarmLaneRuts` and `WharfDeckHeavy` run left to right, `SoilTilth` runs up and down.

## Pictures
`previews/<name>.png` shows the sample panel, `<name>_detail.png` a close view. The white figure and the cube are for scale only and stand only next to the larger panels.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. Missing texture sets are drawn first; all of them together take about half an hour on four processor cores.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Seams:** every map was compared at its left and right and at its top and bottom edge. All 32 surfaces join without a step. Of the 8 decals, three do not join from top to bottom (`DecalDampRising`, `DecalDripsSalt`, `DecalMossBlanket`): they run out towards one side on purpose and must not be stacked vertically.

## Known weak points
* Nothing here has been seen in Unreal: scale, displacement, decals and materials are untested there.
* **Large areas show the repeat.** Marks such as the wet corners in `CobbleArcsWet`, the patches in `PlasterLostFields` and the driftwood in `StormBeachCobbles` are found again after two tiles. Break them up with vertex colour, decals or a second scale.
* **The sample panels repeat, on purpose.** Fine panels of the same size are the same board with another material. They are test boards, not modelled objects. The manifest marks them `material_sample`, the decal cards `decal_card`.
* **Relief of more than about 5 cm looks wrong at grazing angles without displacement:** `LimestoneRockFaced`, `ClayBarrelRoof`, `CliffThickBeds`, `StormBeachCobbles`. The outline of a wall stays straight. Near the player use modelled pieces.
* The rope maps are flat pictures of parallel turns, not a rope. Put them on a tube.
* The foot prints in `DecalFootTrack` are the same in every tile.
