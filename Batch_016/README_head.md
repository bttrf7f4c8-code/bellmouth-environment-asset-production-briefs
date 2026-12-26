# Batch_016 - Tileable surfaces, decals and wayfinding

Forty families: sixteen tileable materials (rows 0461 to 0476), four decals (0477 to 0480) and twenty signs (0481 to 0500).

## Surfaces and decals: what you get

The product of rows 0461 to 0480 is the **texture set**, not the mesh. Each row has a sample panel of exactly one tile, so that you can judge the material at true size; do not place the panels in the level.

| File | Content | Import |
|---|---|---|
| `T_BM_<name>_BC` | base colour; for decals with opacity in the alpha channel | sRGB on |
| `T_BM_<name>_N` | normal, DirectX green | Normalmap |
| `T_BM_<name>_ORM` | occlusion, roughness, metallic | sRGB off, Masks |
| `T_BM_<name>_H` | height, black = lowest. The real range in millimetres is in `height_ranges_mm.json` | sRGB off, Grayscale |

All sixteen surfaces tile in both directions. They were drawn by code (`orra_surfaces.py`); there is no photograph and no outside image in them.

### Material setup for the surfaces

Make one instance of `M_BM_Master` per surface (`UNREAL_IMPORT.md`, section 4) and set the tile size from the table below.

```
UV        = world or mesh UV in metres / TileSize
Height    = H.r * RangeMM / 10                    // centimetres, from height_ranges_mm.json
Roads and ground:  Nanite tessellation: Displacement = H.r, Magnitude = RangeMM / 10, Center = 0.5
Walls and roofs:   no displacement. Bump offset with the same range if you need depth close up
```
Displacement on Nanite costs time on every pixel it covers. Use it on the ground near the player, not on walls. This was not measured, because there is no Unreal here.

### Material setup for the decals

```
Material domain  Deferred Decal          Blend mode  Translucent
BaseColor = BC.rgb     Opacity = BC.a * Strength     Normal = N     Roughness = ORM.g
DecalSize = (20, 50, 50) for the 1 m decals          // half sizes in centimetres, projection along the decal's X
```
* The colour runs on under the transparent parts, so distant mip levels get no dark rim.
* On Nanite meshes and for many copies use the card as a mesh decal instead: blend mode Masked with BC.a as opacity mask, 2 mm in front of the surface.
* Decals need `Support Decal Buffer` switched on in the project settings. Ask before you change that in the live project.

## Signs: rules for this set

* **Lettering is geometry**, drawn stroke by stroke for this project (`orra_letters.py`). No font file is used, so there is no font licence to check. The words are plain English.
* **Every sign with words has a twin without words** (`_Blank`). Put your own text on it: `make_word.py "NORTH PIER" --height 7.5` writes raised letters as a separate FBX in the same hand.
* **Pictures carry the meaning, words repeat it.** Each trade has one picture: basket, barley, bridge, peak, ferry, leaf, book, drop. They are used the same way on every sign.
* **The town mark** (low sun over two waves in a ring) is the one from the earlier batches. It is a civic sign, not an emblem of any group in the story.
* Wall signs have their back on the plane y = 0 and face -Y (Unreal: +Y). Standing signs have their pivot at ground level.
* **Writing fields:** `M_BM_SignField` on the ferry board (24 fields) and the meridian sign shows its texture once per field, UV 0 to 1.

## What goes together

| Use | Pieces |
|---|---|
| Way into town | 0481, 0483, 0488, 0500 |
| Harbor | 0482, 0489, 0490, with the ferry ORRA-0405 |
| Lanes and houses | 0487 with its ten loose number tiles, 0498 |
| Public buildings | 0491 (open and closed), 0492, 0493, 0494 |
| Paths outside town | 0484, 0485, 0486, 0499 |
| Small service signs | 0495, 0496, 0497 |
