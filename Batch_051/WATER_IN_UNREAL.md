# Importing Batch_051 into Unreal (not tested in the engine)

Work in a sandbox project. Import into a staging folder, for example `/Game/_Staging/Batch_051/`, never over existing content.

## 1. Meshes
FBX import: **Combine Meshes on**, **Auto Generate Collision off** (the `UCX_` hulls are in the file), import scale 1.0, *Vertex Color Import Option: Replace*, normals *Import Normals and Tangents*.
* Solid meshes (bed, stones, walls, plants): **Nanite on**, keep vertex colours. Preserve Area for the pieces with reeds or grass.
* Water meshes (`*_WaterSurface`, `*_PoolSurface`, `*_WaterSheet`, `*_TwoDrops`, `*_TwoCurtains`, `Inlet*`, `Harbour*`, foam, puddles): **Nanite off**, shadow casting off, no collision. Give swimming or wading its own water volume.
* Place the solid mesh and its water at the same transform. The connection points of `manifest.json` (`snap.connections`) are in metres; Unreal X = X, Unreal Y = -Y, Unreal Z = Z, times 100.

## 2. Textures
`_BC` sRGB on. `_N` Normalmap, sRGB off, DirectX green, no flip. `_ORM` and `_M` Masks, sRGB off. The three water maps have no other set:

| File | Use |
|---|---|
| `T_BM_WaterRipple_N` | ripple normal, tiles every 1 m |
| `T_BM_WaterFoam_M` | foam height with a flat histogram, tiles every 2 m (sample at UV x 0.5) |
| `T_BM_WaterfallStreaks_M` | streaks of falling water, along U |
| `T_BM_HarborEdgeMask_M` | large foam mask for the harbour, UV / 8 |

## 3. Water materials
| Slot | Shading model | Why |
|---|---|---|
| `M_BM_WaterSurface` | **Single Layer Water** | real depth absorption, one layer of cost |
| `M_BM_WaterfallSheet` | Translucent (Surface TranslucencyVolume), or Masked with dithering when a fall fills the screen | several sheets overlap |
| `M_BM_FoamEdge`, `M_BM_PuddleFilm` | Translucent, or a deferred decal | films a few millimetres thick |

1. **Normals:** ripple map twice, at UV0 and at UV0 x 0.43, panned along U at `Speed x VertexColor.B` and 0.6 of that, joined with BlendAngleCorrectedNormals. Start with a strength of 0.6 for the river, 0.2 for ponds, wells and the marsh.
2. **Colour:** absorption about (0.35, 0.10, 0.08) per metre for the river and the rill, more in green and blue for the marsh and the flooded path. The units need tuning by eye.
3. **Foam:** vertex G is the coverage, the map gives the pattern: `Foam = smoothstep(1 - G, 1 - G + 0.22, M)`. Lerp colour to 0.7, roughness to 0.6, opacity to 0.92.
4. **Falls:** `M_BM_WaterfallSheet` with the streak map at UV0, a softer edge of 0.6, times 0.7, plus `0.18 x G` as a thin film; pan along +U at 3 to 6 m/s.
5. **Puddles:** G is the edge mask: `Opacity = 1 - G`.
6. **Roughness** 0.03 to 0.08, **Specular** 0.255.
7. Mist, splash and spray are not meshes. Put Niagara emitters at the feet of `1652`, `1653`, `1658`, `1660`, `2658` and `2660`; the notes of the falls give the points.

## 4. Leaves
`M_BM_FoliageAtlas` and `M_BM_ReedBlade` need **Two Sided** and a masked or two-sided foliage shading model. The other materials are single sided.

## 5. First check
Import `ORRA-1654` and measure the module from `upstream` to `downstream`: exactly 400 cm. The tops of the five blocks lie 15 cm above the water sheet. If that is right, the scale is right for the whole set.
