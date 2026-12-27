# Tool E: material library and trim sheets

An index and a health check of all shared materials of the batches, three trim sheets, and one set of shader inputs for wetness and wear.

**Not tested in Unreal.** There is no editor in the build environment. The pictures come from Blender.

| File | What it is |
|---|---|
| `library/materials.md`, `.csv`, `.json` | every shared material: class, texture set to import, size of one tile, pixels per metre, channels, flags, number of assets, source |
| `library/checks.md`, `.json` | result of the checks, with the materials that fail by name |
| `trims/` | three trim sheets (2 m wide, 2K, BC / N / ORM), a layout file per sheet, three demonstration pieces as FBX with collision, previews |
| `SHADER_INPUTS.md`, `shader_inputs.json` | the shared inputs for wetness and wear: names, ranges, defaults, values per material class |
| `UNREAL_RECIPE.md`, `material_graph.svg` | import settings, packing notes, the master material node by node, its instances |
| `previews/` | eight materials dry to tide-wet and new to worn, and the masks alone |
| `material_library.py`, `trim_sheets.py`, `trim_demo.py`, `surface_state.py`, `wear_wet_demo.py`, `material_graph.py` | the scripts that make all of this |

The surfaces themselves stay in the batches (016, 042, 064 and others). Nothing is copied or remade here.

## Use
```
python tools/E_material_library/material_library.py         index and checks again, after a new batch (1 min; from nothing with --fresh: 6 min)
python tools/E_material_library/trim_sheets.py              the three trim sheets (2 min)
python tools/E_material_library/trim_demo.py                demonstration pieces, FBX check and previews (needs bpy; after trim_sheets.py)
python tools/E_material_library/wear_wet_demo.py            pictures of wetness and wear (needs bpy)
python -m unittest tools/E_material_library/test_material_library.py
```
Index, checks and trim sheets need Python 3, numpy and Pillow. Same input, same output.

## The index
All values are read from the files: manifests, PNG headers and pixels, FBX meshes. "Import from" names one batch per texture set; the copies in the other batches are byte-identical (compared by SHA-256). Import each set once into one shared folder. A tinted material names the set of its base material and the tint.

## The checks
**ok** = inside the limits. **look** = outside, may be wanted. **wrong** = would be visible in the game or breaks a rule. The limits stand in `checks.json`.

| Check | How it is measured |
|---|---|
| seam | difference across the wrap, for all four edges and 16 pieces of each edge, divided by the strongest line inside the picture. Above 1.15 the edge is the hardest line of the texture. If an edge does not match, the UVs of all meshes with this material are read: a sheet whose edge no mesh crosses is ok |
| normal | length of the vectors, blue above 0, average tilt near 0, average slope |
| normal green | only with the right sign can red and green belong to one height field. Where a height map exists, it has to agree too. All sets are DirectX |
| roughness, occlusion | range, share of values clipped at 0 or 1, average occlusion |
| metallic | share of pixels between 0.1 and 0.9. Allowed where corrosion meets metal; "look" above 20 percent |
| albedo | share of pixels below sRGB 30 or above 240 and the average. Bare metal is judged apart ("metal colour"), because its base colour is the colour of the reflection |
| baked light | does the brightness follow the slope of the normal map in one direction? r above 0.20 is reported, with the direction |
| texel density | outside 400 to 4,200 pixels per metre. Small things that fit once on their sheet are not counted |

The index covers the batches. The three trim sheets go through the same measurements in the tests.

State on 2026-12-27: nothing is marked wrong. The seam check had found `RopeFibre`, `ClamShell`, `Anemone` and `DragonflyWing`; they were corrected in all batches on that day.

Limits of the method: the seam check sees hard lines, not a pattern that repeats visibly. The light check needs relief in the normal map; on a flat one it can say nothing.

## Trim sheets
| Sheet | Bands |
|---|---|
| `TrimLimestone` | plinth, quoin, coping, cornice, string course, worn step nosing, reveal, soffit with drip groove |
| `TrimTimber` | old and dark beam face, end grain (8 cells), 4 board edges, varnished rail, handrail, plank, dark green frame, louvre and moulding with worn edges, cream moulding |
| `TrimIronCopper` | riveted flange, plate, angle, worn plate edge, bolt row, flutes, worn iron rail, copper gutter lip, standing seam, pipe, brass strip, brass collar |

![Bands of the iron and copper sheet](trims/previews/TrimIronCopper_bands.png)

Rules for modelling with them:
1. The sheets repeat **along U only**: 1 UV = 2 m, 1,024 pixels per metre. In V stay inside one band. The layout file (`trims/<sheet>.json`) gives each band in pixels, in UV for Unreal and for Blender, and in metres. Keep the true height, or the grain and the rivets change size.
2. `relief_in_normal_map_mm` is the depth that is already painted into the normal map. Put such a band on one flat or tilted strip. If you model the moulding, take a band with 0. Otherwise the light sees the moulding twice.
3. `zones_mm` tells where a bevel, a tread or a nose lies inside a band. Put the edge loops there. Then the painted wear sits on the real edge.
4. `cuts_u_m` lists the joints. End a stone there and no block is cut in half.
5. `up` tells which side of the band faces up. Run marks, damp and moss follow from it.
6. A closed ring (pipe, rail) needs a whole number of repeats, or a joint on the hidden side.

The demonstration pieces are **not placement assets**. They show each band on a mesh: a parapet with pier and steps, a porch bay with shutters, a bay of a glass hall with gutter and downpipe. `trims/manifest.json` has the layout of a batch, so tools M (check) and N (staging) read it.

## Wetness and wear
No extra textures and no dirt noise. The masks come from what the meshes already carry: vertex colours, height above the pivot, direction of the face, the bevel, and the hollows in the occlusion channel.

| Effect | Where it appears |
|---|---|
| rain | faces that look up most, undersides stay dry. Porous materials darken first and shine later |
| tide | up to one world height, with a fading band and a green-brown shade |
| run marks | below a ledge, on upright faces |
| moss | painted places (vertex colour G), not where people rub |
| polish by hands | around a touch height; by feet on a path over the pivot |
| edge wear | on bevels, more where people touch; shows `WornColor`: wood under paint, iron under paint, fresh stone |
| sun | faces towards the sun, not the hollows: paler, less colour, duller |

![Dry to wet](previews/wetness_1.png)
![New to worn](previews/wear_2.png)

More: `previews/wetness_2.png`, `wear_1.png`, `masks.png`.

All new amounts are 0 by default, and then the result equals the master material of `shared/UNREAL_IMPORT.md`, section 4. A test proves this. Another test reads the formulas out of `UNREAL_RECIPE.md` and compares them with the code that made the pictures.

## Weak points
* `Curv` (edge wear without a mask) comes from screen-space derivatives in the recipe, and from the mesh in the pictures. Whether it is clean enough on Nanite meshes has to be seen in the editor.
* `Local Position` of instanced meshes depends on the node and version. If all instances share one pivot, the touch height is wrong and `UseAmount` should stay 0 there.
* The trim sheets carry their edge wear painted in. It repeats every 2 m; shift U from piece to piece.
* The limits of the checks were chosen for this project; they are no standard.
